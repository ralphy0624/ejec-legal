#!/usr/bin/env python3
"""
Genera las páginas individuales de cada área de práctica (carpeta/index.html).

Uso (desde la raíz del sitio):
    python3 herramientas/generar_servicios.py

Para cambiar textos de un servicio, edite la lista SERVICIOS de abajo y vuelva a ejecutar.
"""
import html
import json
import os
from urllib.parse import quote

SITIO = "https://ejec.legal"
WA = "50760865521"
TEL = "+5073194532"
TEL_VISIBLE = "319-4532"

SERVICIOS = [
    {
        "slug": "derecho-penal",
        "nav": "Penal",
        "nombre": "Derecho Penal",
        "title": "Abogado Penalista en Panamá | Evans-Cajiao",
        "description": "Defensa penal y querellas en el Sistema Penal Acusatorio. Víctimas e investigados, desde la investigación hasta el juicio. Consulte por WhatsApp.",
        "h1": "Abogado penalista <em>en Panamá</em>",
        "eyebrow": "Derecho Penal · Sistema Penal Acusatorio",
        "img": "derecho-penal",
        "alt": "Balanza de la justicia y mazo de juez sobre un escritorio de madera oscura, símbolo de la defensa penal",
        "intro": "Una citación de la Fiscalía, una denuncia en su contra o haber sido víctima de un delito son situaciones que exigen actuar con rapidez y con una estrategia clara. Como abogados penalistas en Panamá, le acompañamos en todas las etapas del Sistema Penal Acusatorio, regulado por el Código Procesal Penal (Ley 63 de 2008): desde la primera entrevista en Fiscalía hasta el juicio oral. Representamos tanto a víctimas y querellantes que buscan que se investigue y repare el daño, como a personas investigadas que necesitan una defensa técnica seria, oportuna y respetuosa de sus garantías.",
        "servicios": [
            ("Querellas y denuncias", "Redactamos y presentamos su querella ante el Ministerio Público y le constituimos como querellante."),
            ("Representación de víctimas", "Le acompañamos para que sus derechos y su pretensión de reparación sean escuchados en el proceso."),
            ("Defensa técnica de investigados", "Le asistimos desde la primera citación, entrevista o aprehensión, protegiendo sus derechos fundamentales."),
            ("Audiencias ante el Juez de Garantías", "Comparecemos en control de aprehensión, imputación, medidas cautelares y demás audiencias de la investigación."),
            ("Medidas cautelares", "Solicitamos, nos oponemos o pedimos la revisión de medidas como la detención provisional o el impedimento de salida."),
            ("Archivo y salidas alternas", "Gestionamos solicitudes de archivo, acuerdos de pena y criterios de oportunidad, cuando proceden."),
            ("Juicio oral", "Preparamos la teoría del caso, los testigos y la prueba, y litigamos ante el Tribunal de Juicio."),
        ],
        "cuando": [
            "Recibió una citación de la Fiscalía o se enteró de que existe una querella o denuncia en su contra.",
            "Fue víctima de un delito (estafa, hurto, apropiación indebida, lesiones, entre otros) y quiere que se investigue y se repare el daño.",
            "Un familiar fue aprehendido y tiene audiencia ante el Juez de Garantías.",
        ],
        "faq": [
            ("¿Necesito un abogado si solo me citaron a una entrevista en Fiscalía?",
             "Es muy recomendable. Lo que usted declare en esa etapa puede influir en el curso de la investigación, y no siempre está claro si se le cita como testigo, como víctima o como posible investigado. Un abogado penalista puede revisar el motivo de la citación, explicarle sus derechos —incluido el derecho a no declarar en su contra— y acompañarle a la diligencia para que su intervención sea informada y prudente."),
            ("¿Qué diferencia hay entre presentar una denuncia y una querella?",
             "La denuncia pone en conocimiento del Ministerio Público un hecho que podría ser delito; cualquier persona puede presentarla. La querella, en cambio, la presenta la víctima, normalmente por medio de abogado, y le permite participar activamente en el proceso: aportar elementos, solicitar diligencias, intervenir en audiencias y, en su momento, sostener una acusación. Según el caso, le orientamos sobre cuál vía conviene más a sus intereses."),
        ],
        "boton": "Quiero consultar un caso",
        "mensaje": "Hola, Estudio Evans-Cajiao. Necesito orientación sobre un asunto penal (citación, querella o audiencia). ¿Podemos agendar una consulta?",
    },
    {
        "slug": "derecho-civil",
        "nav": "Civil",
        "nombre": "Derecho Civil",
        "title": "Abogado Civil en Panamá: Cobros y Sucesiones | EJEC",
        "description": "Procesos civiles, cobro de deudas, sucesiones, bienes inmuebles y arrendamientos en Panamá. Defendemos su patrimonio. Consulte hoy.",
        "h1": "Abogado civil <em>en Panamá</em>",
        "eyebrow": "Derecho Civil · Patrimonio, cobros y sucesiones",
        "img": "derecho-civil",
        "alt": "Llaves de una casa sobre un contrato firmado, símbolo de asuntos inmobiliarios y sucesiones",
        "intro": "Una deuda que no le pagan, un daño que nadie quiere asumir, una herencia sin repartir o un conflicto con su inquilino pueden afectar seriamente su patrimonio y su tranquilidad. Como abogados civilistas en Panamá, analizamos su caso, le explicamos sus opciones con claridad y defendemos sus intereses ante los juzgados civiles o mediante acuerdos bien documentados. Trabajamos procesos ordinarios, ejecutivos y cautelares, sucesiones, asuntos inmobiliarios y arrendamientos, siempre buscando la vía más eficiente para usted.",
        "servicios": [
            ("Procesos ordinarios", "Demandamos o contestamos reclamaciones civiles de mayor complejidad ante los tribunales."),
            ("Procesos ejecutivos y cobro de deudas", "Reclamamos judicialmente obligaciones respaldadas en documentos como pagarés, letras o contratos."),
            ("Medidas cautelares", "Solicitamos secuestros y otras medidas para asegurar bienes mientras se resuelve el proceso."),
            ("Responsabilidad civil", "Reclamamos o defendemos la indemnización de daños y perjuicios contractuales o extracontractuales."),
            ("Sucesiones testadas e intestadas", "Tramitamos la apertura de la sucesión, la declaratoria de herederos y la adjudicación de bienes."),
            ("Bienes inmuebles", "Revisamos títulos, promesas y compraventas, y atendemos conflictos sobre propiedad y posesión."),
            ("Arrendamientos", "Redactamos contratos y le asistimos en conflictos entre arrendador y arrendatario."),
        ],
        "cuando": [
            "Le deben dinero, tiene un documento que lo respalda y el deudor no responde.",
            "Falleció un familiar y es necesario tramitar la sucesión para disponer de sus bienes o cuentas.",
            "Va a comprar o alquilar un inmueble, o tiene un conflicto con el propietario o el inquilino.",
        ],
        "faq": [
            ("¿Qué es una sucesión intestada y cuándo se necesita?",
             "Es el proceso que se tramita cuando una persona fallece sin haber dejado testamento. Mediante este trámite, el juez declara quiénes son los herederos según la ley y se ordena la adjudicación de los bienes. Suele ser necesario para que los herederos puedan disponer de inmuebles, vehículos, cuentas bancarias u otros activos del fallecido. Si existe testamento, el trámite es distinto: se trata de una sucesión testada."),
            ("¿Puedo asegurar los bienes de mi deudor antes de que termine el juicio?",
             "En muchos casos, sí. La ley permite solicitar medidas cautelares, como el secuestro de bienes, para evitar que el deudor se desprenda de su patrimonio mientras dura el proceso. Su procedencia depende del tipo de reclamación, de los documentos que la respaldan y de los requisitos que fije el juez, que pueden incluir una caución. Evaluamos su caso para determinar si es viable y conveniente."),
        ],
        "boton": "Consultar un asunto civil",
        "mensaje": "Hola, Estudio Evans-Cajiao. Tengo una consulta civil (cobro, sucesión, inmueble o arrendamiento). ¿Podemos conversar?",
    },
    {
        "slug": "derecho-comercial",
        "nav": "Comercial",
        "nombre": "Derecho Comercial",
        "title": "Abogado Comercial y Sociedades en Panamá | EJEC",
        "description": "Constitución de sociedades anónimas, contratos mercantiles, actas y litigios comerciales en Panamá. Asesoría para empresas y emprendedores.",
        "h1": "Abogado comercial <em>en Panamá</em>",
        "eyebrow": "Derecho Comercial · Empresas y emprendedores",
        "img": "derecho-comercial",
        "alt": "Plumas estilográficas sobre documentos corporativos y un sello de lacre",
        "intro": "Un negocio crece mejor cuando sus bases jurídicas están en orden. Como abogados comerciales en Panamá, acompañamos a emprendedores, empresas familiares y compañías establecidas en la constitución de sociedades anónimas, la redacción de contratos, la preparación de actas y poderes, y la organización de su gobierno corporativo. Cuando surgen diferencias con socios, clientes o proveedores, le asesoramos para negociar con respaldo o, si hace falta, para llevar la disputa ante los tribunales. Nuestro objetivo es que usted tome decisiones empresariales con seguridad jurídica.",
        "servicios": [
            ("Constitución de sociedades anónimas", "Estructuramos y constituimos su sociedad, con un pacto social adaptado a su negocio."),
            ("Contratos mercantiles", "Redactamos y revisamos contratos de compraventa, distribución, servicios, suministro y confidencialidad."),
            ("Actas y resoluciones", "Preparamos actas de junta de accionistas y de junta directiva para su protocolización e inscripción."),
            ("Poderes", "Redactamos poderes generales y especiales para la gestión de la empresa o de sus bienes."),
            ("Gobierno corporativo", "Le asesoramos en pactos de accionistas, dignatarios, directores y reglas internas de decisión."),
            ("Disputas y cobros comerciales", "Gestionamos cobros extrajudiciales y judiciales, y litigios entre socios o con terceros."),
        ],
        "cuando": [
            "Va a iniciar un negocio o a asociarse con otras personas y quiere hacerlo con una estructura adecuada.",
            "Debe firmar un contrato importante y necesita que alguien revise sus riesgos antes de comprometerse.",
            "Un cliente o socio incumplió y necesita recuperar lo que se le debe o proteger su participación.",
        ],
        "faq": [
            ("¿Por qué constituir una sociedad anónima en Panamá?",
             "La sociedad anónima es una de las figuras más utilizadas en Panamá para organizar negocios y tener bienes, porque permite separar el patrimonio de la empresa del de sus accionistas y facilita la entrada de nuevos socios. Su conveniencia depende de su actividad, de sus obligaciones fiscales y de las reglas vigentes sobre agente residente y beneficiario final. Le explicamos las ventajas y obligaciones antes de constituirla."),
            ("¿Qué debe revisarse antes de firmar un contrato comercial?",
             "Conviene revisar con atención las obligaciones de cada parte, los plazos, el precio y la forma de pago, las garantías, las causales de terminación, las penalidades, la ley aplicable y la forma de resolver conflictos (tribunales o arbitraje). Muchas disputas surgen de cláusulas ambiguas o incompletas. Una revisión jurídica previa le permite negociar mejores condiciones y reducir riesgos antes de comprometerse."),
        ],
        "boton": "Consultar para mi empresa",
        "mensaje": "Hola, Estudio Evans-Cajiao. Necesito asesoría comercial (sociedad, contrato, actas o cobro). ¿Podemos agendar una reunión?",
    },
    {
        "slug": "derecho-de-familia",
        "nav": "Familia",
        "nombre": "Derecho de Familia",
        "title": "Abogado de Familia y Divorcio en Panamá | Evans-Cajiao",
        "description": "Divorcio de mutuo acuerdo o contencioso, pensión alimenticia, guarda y crianza y visitas. Trato discreto y humano. Agende su consulta.",
        "h1": "Abogado de familia <em>en Panamá</em>",
        "eyebrow": "Derecho de Familia · Divorcio, pensión y menores",
        "img": "derecho-familia",
        "alt": "Mano de un niño tomando la mano de un adulto, símbolo de guarda, crianza y pensión alimenticia",
        "intro": "Los asuntos de familia tocan lo más importante de su vida, y por eso requieren un abogado que combine firmeza jurídica con sensibilidad humana. Como abogados de familia en Panamá, le acompañamos en divorcios, pensiones alimenticias, guarda y crianza, régimen de visitas, filiación y unión de hecho, conforme al Código de la Familia. Siempre que sea posible, buscamos acuerdos que reduzcan el desgaste emocional; cuando no lo es, defendemos sus derechos ante los juzgados de familia, con discreción y poniendo por delante el bienestar de los menores.",
        "servicios": [
            ("Divorcio por mutuo consentimiento", "Preparamos el acuerdo y tramitamos el proceso cuando ambos cónyuges están de acuerdo."),
            ("Divorcio contencioso", "Le representamos cuando no hay acuerdo, invocando la causal que corresponda a su situación."),
            ("Pensión alimenticia", "Tramitamos su fijación, aumento, disminución o extinción, y el cobro de pensiones atrasadas."),
            ("Guarda y crianza", "Le asistimos para definir con quién vivirán los hijos menores, priorizando su interés superior."),
            ("Régimen de visitas y comunicación", "Proponemos o solicitamos un régimen que mantenga el vínculo con ambos padres."),
            ("Filiación y paternidad", "Tramitamos procesos de reconocimiento o impugnación de la paternidad."),
            ("Unión de hecho", "Gestionamos su reconocimiento y le orientamos sobre sus efectos patrimoniales y familiares."),
        ],
        "cuando": [
            "Decidió divorciarse, con o sin acuerdo de su pareja, y quiere conocer sus derechos y obligaciones.",
            "El padre o la madre de sus hijos no cumple con la pensión, o su situación económica cambió y necesita revisarla.",
            "Necesita definir la guarda, las visitas o el reconocimiento de paternidad de un menor.",
        ],
        "faq": [
            ("¿Se puede aumentar o disminuir una pensión alimenticia ya fijada?",
             "Sí. La pensión alimenticia se fija tomando en cuenta las necesidades de quien la recibe y la capacidad económica de quien la paga. Si alguna de esas circunstancias cambia de forma relevante —por ejemplo, nuevos gastos de estudio o salud del menor, o una variación en los ingresos del obligado— puede solicitarse al juez que la revise. Conviene sustentar la solicitud con pruebas documentales."),
            ("¿Qué ventajas tiene el divorcio por mutuo consentimiento?",
             "Cuando ambos cónyuges están de acuerdo en divorciarse y en los temas esenciales —hijos, pensión, bienes y vivienda—, el proceso suele ser más rápido, menos costoso y menos conflictivo que un divorcio contencioso. El acuerdo debe quedar bien redactado y ser aprobado por el juez, que verifica que proteja adecuadamente a los hijos menores. Le ayudamos a preparar un acuerdo claro y completo."),
        ],
        "boton": "Consultar un asunto de familia",
        "mensaje": "Hola, Estudio Evans-Cajiao. Quisiera orientación confidencial sobre un asunto de familia (divorcio, pensión, guarda o paternidad).",
    },
    {
        "slug": "migracion-y-tramites",
        "nav": "Migración",
        "nombre": "Derecho Administrativo y Migratorio",
        "title": "Abogado de Migración y Residencia en Panamá | EJEC",
        "description": "Residencia temporal y permanente, permisos de trabajo, naturalización y trámites ante ministerios e instituciones públicas de Panamá. Consulte.",
        "h1": "Abogado de migración <em>y trámites ante el Estado</em>",
        "eyebrow": "Derecho Administrativo y Migratorio",
        "img": "migracion",
        "alt": "Documentos de viaje, pluma y globo terráqueo sobre un escritorio, símbolo de trámites de residencia",
        "intro": "Los trámites ante el Estado pueden volverse largos y confusos: requisitos que cambian, expedientes detenidos o resoluciones que le perjudican. Como abogados de migración y derecho administrativo en Panamá, gestionamos sus solicitudes, licencias y permisos ante ministerios e instituciones públicas, y presentamos los recursos correspondientes cuando una decisión no se ajusta a derecho. Además, acompañamos a extranjeros y a sus empleadores en su proceso ante el Servicio Nacional de Migración y el Ministerio de Trabajo, desde la residencia temporal o permanente hasta la naturalización.",
        "servicios": [
            ("Trámites ante instituciones públicas", "Gestionamos solicitudes, licencias, permisos y certificaciones ante ministerios, municipios y entidades del Estado."),
            ("Recursos en vía gubernativa", "Presentamos reconsideración y apelación contra resoluciones administrativas que afecten sus derechos."),
            ("Residencia temporal y permanente", "Preparamos y presentamos su solicitud ante el Servicio Nacional de Migración según la categoría aplicable."),
            ("Programas migratorios especiales", "Le orientamos sobre los programas y categorías vigentes según su nacionalidad y perfil."),
            ("Permisos de trabajo", "Tramitamos su permiso de trabajo ante el Ministerio de Trabajo y Desarrollo Laboral (MITRADEL)."),
            ("Prórrogas y renovaciones", "Gestionamos prórrogas, renovaciones de carné y actualizaciones de su estatus migratorio."),
            ("Naturalización", "Le acompañamos en la solicitud de carta de naturaleza para obtener la nacionalidad panameña."),
        ],
        "cuando": [
            "Usted es extranjero y quiere residir, trabajar o invertir en Panamá de forma legal.",
            "Su empresa necesita contratar personal extranjero o regularizar su situación migratoria y laboral.",
            "Una institución pública negó su solicitud, licencia o permiso, o su trámite lleva mucho tiempo detenido.",
        ],
        "faq": [
            ("¿Qué tipo de residencia puedo solicitar en Panamá?",
             "Depende de su nacionalidad, su actividad y su situación personal. La legislación migratoria contempla distintas categorías de residencia temporal y permanente —por ejemplo, por razones laborales, de inversión, familiares o mediante programas especiales—, cada una con requisitos propios que pueden cambiar con el tiempo. En una consulta revisamos su perfil y le indicamos qué categorías son viables y qué documentos necesitará."),
            ("¿Qué puedo hacer si una institución pública rechaza mi solicitud?",
             "Por lo general, puede impugnar la decisión en la vía gubernativa mediante un recurso de reconsideración ante la misma autoridad y, cuando procede, un recurso de apelación ante su superior. Estos recursos tienen plazos breves y formalidades específicas, por lo que es importante actuar pronto desde la notificación. Agotada la vía gubernativa, en ciertos casos puede acudirse a la jurisdicción contencioso-administrativa."),
        ],
        "boton": "Consultar mi trámite",
        "mensaje": "Hola, Estudio Evans-Cajiao. Necesito asesoría sobre un trámite migratorio o ante una institución pública. ¿Me pueden orientar?",
    },
    {
        "slug": "derecho-maritimo",
        "nav": "Marítimo",
        "nombre": "Derecho Marítimo",
        "title": "Abogado Marítimo en Panamá | Evans-Cajiao",
        "description": "Registro de naves, contratos de fletamento, reclamaciones y procesos marítimos en Panamá. Asesoría para armadores, operadores y gente de mar.",
        "h1": "Abogado marítimo <em>en Panamá</em>",
        "eyebrow": "Derecho Marítimo · Naves, fletamento y reclamaciones",
        "img": "derecho-maritimo",
        "alt": "Buque portacontenedores cruzando unas esclusas al atardecer",
        "intro": "Panamá es un referente mundial en registro de naves y actividad marítima, y este sector requiere asesoría precisa. Como abogados marítimos en Panamá, asistimos a propietarios, operadores, armadores y gente de mar en el registro y la documentación de embarcaciones, la negociación de contratos de transporte y fletamento, y la atención de reclamaciones y procesos ante la jurisdicción marítima. Le ayudamos a cumplir sus obligaciones y a proteger sus intereses frente a terceros.",
        "servicios": [
            ("Registro y documentación de naves", "Gestionamos inscripción, renovaciones y documentación ante la Autoridad Marítima de Panamá."),
            ("Contratos de transporte y fletamento", "Redactamos y revisamos contratos de fletamento, transporte de mercancías y servicios marítimos."),
            ("Reclamaciones marítimas", "Atendemos reclamos por daños a la carga, incumplimientos contractuales y créditos marítimos."),
            ("Procesos marítimos", "Le representamos en procesos ante los tribunales marítimos de Panamá."),
        ],
        "cuando": [
            "Va a registrar, abanderar o transferir una embarcación bajo bandera panameña.",
            "Necesita negociar o revisar un contrato de fletamento o de transporte marítimo.",
            "Tiene un reclamo por daños, pagos pendientes o un conflicto relacionado con una nave o su carga.",
        ],
        "faq": [
            ("¿Qué implica registrar una nave bajo bandera panameña?",
             "Implica inscribir la embarcación en el registro que administra la Autoridad Marítima de Panamá, cumpliendo requisitos de documentación sobre la propiedad, las características técnicas de la nave y las normas de seguridad aplicables. El registro puede ser provisional o permanente, y conlleva obligaciones de mantenimiento y renovación. Le asistimos para reunir la documentación y realizar el trámite de forma ordenada."),
            ("¿Ante quién se resuelven los conflictos marítimos en Panamá?",
             "Panamá cuenta con tribunales marítimos especializados que conocen de las controversias derivadas del comercio y la navegación, como reclamos sobre carga, fletamentos o créditos marítimos. Algunas disputas también pueden someterse a arbitraje si así lo pactaron las partes. Analizamos su contrato y los hechos para determinar la vía adecuada y las medidas que pueden solicitarse."),
        ],
        "boton": "Consultar un asunto marítimo",
        "mensaje": "Hola, Estudio Evans-Cajiao. Tengo una consulta de derecho marítimo (registro de nave, fletamento o reclamación).",
    },
]

WA_ICON = '<svg class="wa-icon" viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3C8.8 3 3 8.7 3 15.8c0 2.5.7 4.9 2 7L3 29l6.4-2c2 1.1 4.3 1.7 6.6 1.7 7.2 0 13-5.7 13-12.8S23.2 3 16 3zm0 23.4c-2.1 0-4.1-.6-5.8-1.6l-.4-.3-3.8 1.2 1.2-3.7-.3-.4c-1.2-1.8-1.8-3.8-1.8-5.9C5.1 9.9 10 5.2 16 5.2s10.9 4.7 10.9 10.6S22 26.4 16 26.4zm6-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1c-.3-.2-1.4-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.2s0-.5.1-.6l.5-.6c.2-.2.2-.4.3-.6s0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4s-1.2 1.1-1.2 2.8 1.2 3.2 1.4 3.4 2.4 3.6 5.8 5c.8.4 1.4.6 1.9.7.8.3 1.5.2 2.1.1.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.6-.4z"/></svg>'
TEL_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.2 15.2 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1l-2.3 2.2z"/></svg>'

e = html.escape


def wa(msg):
    return f"https://wa.me/{WA}?text={quote(msg)}"


def header(prefix):
    return f'''  <a class="skip-link" href="#contenido">Saltar al contenido</a>
  <header class="site-header" id="inicio">
    <nav class="nav" aria-label="Navegación principal">
      <a href="{prefix}" class="brand" aria-label="Estudio Jurídico Evans-Cajiao – inicio">
        <img class="brand-logo" src="{prefix}img/logo-96.png" alt="Logo del Estudio Jurídico Evans-Cajiao" width="56" height="56">
        <span class="brand-text">
          <span class="brand-small">Estudio Jurídico</span>
          <span class="brand-name">Evans-Cajiao</span>
        </span>
      </a>
      <button class="nav-burger" type="button" aria-expanded="false" aria-controls="menu" aria-label="Abrir menú"><span></span></button>
      <ul class="nav-links" id="menu">
        <li><a href="{prefix}#servicios">Servicios</a></li>
        <li><a href="{prefix}#firma">La Firma</a></li>
        <li><a href="{prefix}#proceso">Cómo trabajamos</a></li>
        <li><a href="{prefix}#preguntas">Preguntas</a></li>
        <li><a href="{prefix}en/panama-residency/" hreflang="en" lang="en" class="nav-lang">English</a></li>
        <li><a href="{prefix}#contacto" class="nav-cta">Contáctenos</a></li>
      </ul>
    </nav>'''


def footer(prefix):
    links = "\n".join(f'        <a href="{prefix}{s["slug"]}/">{e(s["nav"])}</a>' for s in SERVICIOS)
    return f'''  <footer class="site-footer">
    <div class="container footer-inner">
      <div class="footer-id">
        <img src="{prefix}img/logo-96.png" alt="" width="52" height="52" loading="lazy">
        <div>
          <p class="footer-brand">Estudio Jurídico Evans-Cajiao</p>
          <p class="footer-small">Mgter. Ralph R. Evans · Idoneidad No. 11557 &nbsp;|&nbsp; Lic. Gabriel Cajiao · Idoneidad No. 19650</p>
          <p class="footer-small">Calle 51 Este y Calle Manuel María Icaza, Edificio Magna Corp., Piso 5, Oficina 505, Bella Vista, Ciudad de Panamá</p>
        </div>
      </div>
      <nav aria-label="Áreas de práctica">
{links}
      </nav>
    </div>
    <div class="container">
      <p class="disclaimer">
        La información de este sitio es de carácter general y no constituye asesoría legal.
        El envío de un mensaje no crea una relación abogado-cliente.
        © <span id="year">2026</span> Estudio Jurídico Evans-Cajiao. Todos los derechos reservados.
      </p>
    </div>
  </footer>

  <a class="wa-float" href="{wa("Hola, quisiera hacer una consulta legal.")}" target="_blank" rel="noopener" aria-label="Escríbanos por WhatsApp">
    {WA_ICON.replace('class="wa-icon" ', '')}
    <span class="wa-float-label">Escríbanos por WhatsApp</span>
  </a>
  <nav class="mobile-bar" aria-label="Contacto rápido">
    <a class="mb-wa" href="{wa("Hola, quisiera hacer una consulta legal.")}" target="_blank" rel="noopener">{WA_ICON.replace('class="wa-icon" ', '')} WhatsApp</a>
    <a class="mb-tel" href="tel:{TEL}">{TEL_ICON} Llamar</a>
  </nav>

  <script src="{prefix}main.js?v=6" defer></script>'''


def pagina(s):
    url = f"{SITIO}/{s['slug']}/"
    img_l = f"../img/servicios/{s['img']}-1400.jpg"
    img_s = f"../img/servicios/{s['img']}-720.jpg"
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Service",
                "@id": url + "#servicio",
                "name": s["nombre"],
                "serviceType": s["nombre"],
                "description": s["description"],
                "url": url,
                "image": f"{SITIO}/img/servicios/{s['img']}-1400.jpg",
                "areaServed": {"@type": "Country", "name": "Panamá"},
                "provider": {"@id": f"{SITIO}/#firma"},
                "hasOfferCatalog": {
                    "@type": "OfferCatalog",
                    "name": s["nombre"],
                    "itemListElement": [
                        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n, "description": d}}
                        for n, d in s["servicios"]
                    ],
                },
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{SITIO}/"},
                    {"@type": "ListItem", "position": 2, "name": s["nombre"], "item": url},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in s["faq"]
                ],
            },
        ],
    }
    servicios = "\n".join(
        f"            <li><strong>{e(n)}</strong><span>{e(d)}</span></li>" for n, d in s["servicios"]
    )
    cuando = "\n".join(f"            <li>{e(c)}</li>" for c in s["cuando"])
    faq = "\n".join(
        f'''          <details class="faq">
            <summary>{e(q)}</summary>
            <p>{e(a)}</p>
          </details>''' for q, a in s["faq"]
    )
    hreflang = ""
    if s["slug"] == "migracion-y-tramites":
        hreflang = (f'\n  <link rel="alternate" hreflang="es" href="{url}">'
                    f'\n  <link rel="alternate" hreflang="en" href="{SITIO}/en/panama-residency/">'
                    f'\n  <link rel="alternate" hreflang="x-default" href="{url}">')
    otras = "\n".join(
        f'              <li><a href="../{o["slug"]}/">{e(o["nombre"])}</a></li>' for o in SERVICIOS if o is not s
    )
    return f'''<!DOCTYPE html>
<html lang="es-PA">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(s["title"])}</title>
  <meta name="description" content="{e(s["description"])}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="{url}">{hreflang}
  <meta name="theme-color" content="#1B1F3B">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="es_PA">
  <meta property="og:site_name" content="Estudio Jurídico Evans-Cajiao">
  <meta property="og:title" content="{e(s["title"])}">
  <meta property="og:description" content="{e(s["description"])}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITIO}/og-image.png">
  <meta property="og:image:alt" content="Estudio Jurídico Evans-Cajiao, abogados en Panamá">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="../img/favicon-48.png" type="image/png">
  <link rel="apple-touch-icon" href="../img/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&family=Manrope:wght@400;500;600;700&display=swap">
  <link rel="stylesheet" href="../styles.css?v=6">
  <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
  </script>
</head>
<body>
{header("../")}
    <nav class="breadcrumb" aria-label="Ruta de navegación">
      <ol>
        <li><a href="../">Inicio</a></li>
        <li><a href="../#servicios">Servicios</a></li>
        <li aria-current="page">{e(s["nombre"])}</li>
      </ol>
    </nav>
    <div class="svc-hero">
      <div class="hero-copy">
        <p class="eyebrow">{e(s["eyebrow"])}</p>
        <h1>{s["h1"]}</h1>
        <p class="hero-lead">{e(s["description"])}</p>
        <div class="hero-actions">
          <a class="btn btn-gold" href="{wa(s["mensaje"])}" target="_blank" rel="noopener">{WA_ICON} {e(s["boton"])}</a>
          <a class="btn btn-ghost" href="tel:{TEL}">Llamar: {TEL_VISIBLE}</a>
        </div>
      </div>
      <div class="svc-media">
        <img src="{img_l}" srcset="{img_s} 720w, {img_l} 1200w" sizes="(max-width: 960px) 100vw, 480px" alt="{e(s["alt"])}" width="1200" height="675" fetchpriority="high">
      </div>
    </div>
  </header>

  <main id="contenido">
    <section class="section section-white">
      <div class="container svc-body">
        <div>
          <p class="section-intro" style="color: var(--text); max-width: none; font-size: 1.1rem;">{e(s["intro"])}</p>

          <h2>Cómo le ayudamos</h2>
          <ul class="svc-list">
{servicios}
          </ul>

          <h2>Cuándo contactarnos</h2>
          <ol class="svc-when">
{cuando}
          </ol>

          <h2 id="preguntas">Preguntas frecuentes</h2>
{faq}
        </div>

        <aside class="svc-aside">
          <div class="aside-card">
            <h3>Hablemos de su caso</h3>
            <p>Cuéntenos su situación por WhatsApp o llámenos. Atención de lunes a viernes, 8:00 a.m. – 5:00 p.m., en Bella Vista o de forma virtual, en español e inglés.</p>
            <a class="btn btn-gold" href="{wa(s["mensaje"])}" target="_blank" rel="noopener">{WA_ICON} Escribir por WhatsApp</a>
            <a class="btn btn-ghost" href="tel:{TEL}">Llamar: {TEL_VISIBLE}</a>
          </div>
          <div class="aside-links">
            <h3>Otras áreas de práctica</h3>
            <ul>
{otras}
            </ul>
          </div>
        </aside>
      </div>
    </section>

    <section class="svc-cta">
      <h2>¿Necesita orientación en {e(s["nombre"].lower().replace("derecho ", "derecho "))}?</h2>
      <p>La primera conversación es el paso más importante. Le explicamos sus opciones con claridad antes de dar el primer paso.</p>
      <div class="hero-actions">
        <a class="btn btn-gold" href="{wa(s["mensaje"])}" target="_blank" rel="noopener">{WA_ICON} {e(s["boton"])}</a>
        <a class="btn btn-ghost" href="tel:{TEL}">Llamar: {TEL_VISIBLE}</a>
      </div>
    </section>
  </main>

{footer("../")}
</body>
</html>
'''


EN = {
    "title": "Panama Immigration & Residency Lawyer | EJEC",
    "description": "Bilingual lawyers in Panama City: temporary and permanent residency, work permits, renewals and naturalization. Message us on WhatsApp.",
    "intro": "Planning to live, work or invest in Panama? Our firm assists foreign nationals and their employers throughout the immigration process: temporary and permanent residency, work permits, renewals and naturalization. We review your profile, explain the options available under current regulations and handle your application before Panama's National Immigration Service (Servicio Nacional de Migración) and the Ministry of Labor. We serve clients in English and Spanish, in our office in Bella Vista, Panama City, or remotely.",
    "servicios": [
        ("Temporary and permanent residency", "We prepare and file your residency application under the category that fits your nationality, activity and personal situation."),
        ("Special immigration programs", "We advise you on the programs and categories currently in force and whether you qualify."),
        ("Work permits", "We process work permits before the Ministry of Labor (MITRADEL) for you or for your employees."),
        ("Renewals and extensions", "We handle extensions, ID card renewals and updates to your immigration status."),
        ("Naturalization", "We guide you through the application to become a Panamanian citizen."),
        ("Government procedures", "We manage licenses, permits and appeals before ministries and public institutions."),
    ],
    "cuando": [
        "You want to move to Panama to live, retire, work or invest, and need to know which residency option fits you.",
        "Your company wants to hire foreign staff or regularize their immigration and work status.",
        "Your application was denied, is stalled, or your permit is about to expire.",
    ],
    "faq": [
        ("What type of residency can I apply for in Panama?",
         "It depends on your nationality, your activity and your personal situation. Panamanian immigration law provides several temporary and permanent residency categories, for example for work, investment, family ties or special programs, each with its own requirements, which can change over time. In a consultation we review your profile and tell you which options are viable and which documents you will need."),
        ("Do I need to be in Panama to start the process?",
         "Some steps can be prepared remotely, such as reviewing your eligibility and gathering and legalizing documents, but most residency applications require you to appear in person at certain stages. We plan the process with you so that your trips to Panama are as efficient as possible."),
    ],
    "mensaje": "Hello, Evans-Cajiao Law Firm. I would like advice on residency or a work permit in Panama.",
}


def pagina_en():
    url = f"{SITIO}/en/panama-residency/"
    es_url = f"{SITIO}/migracion-y-tramites/"
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Service",
                "@id": url + "#service",
                "name": "Immigration and residency services in Panama",
                "serviceType": "Immigration law",
                "description": EN["description"],
                "url": url,
                "inLanguage": "en",
                "image": f"{SITIO}/img/servicios/migracion-1400.jpg",
                "areaServed": {"@type": "Country", "name": "Panama"},
                "provider": {"@id": f"{SITIO}/#firma"},
                "availableChannel": {"@type": "ServiceChannel", "serviceUrl": url, "availableLanguage": ["English", "Spanish"]},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITIO}/"},
                    {"@type": "ListItem", "position": 2, "name": "Panama residency", "item": url},
                ],
            },
            {
                "@type": "FAQPage",
                "inLanguage": "en",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in EN["faq"]
                ],
            },
        ],
    }
    servicios = "\n".join(f"            <li><strong>{e(n)}</strong><span>{e(d)}</span></li>" for n, d in EN["servicios"])
    cuando = "\n".join(f"            <li>{e(c)}</li>" for c in EN["cuando"])
    faq = "\n".join(f'''          <details class="faq">
            <summary>{e(q)}</summary>
            <p>{e(a)}</p>
          </details>''' for q, a in EN["faq"])
    link = wa(EN["mensaje"])
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(EN["title"])}</title>
  <meta name="description" content="{e(EN["description"])}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="en" href="{url}">
  <link rel="alternate" hreflang="es" href="{es_url}">
  <link rel="alternate" hreflang="x-default" href="{es_url}">
  <meta name="theme-color" content="#1B1F3B">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="en_US">
  <meta property="og:site_name" content="Estudio Jurídico Evans-Cajiao">
  <meta property="og:title" content="{e(EN["title"])}">
  <meta property="og:description" content="{e(EN["description"])}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITIO}/og-image.png">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="../../img/favicon-48.png" type="image/png">
  <link rel="apple-touch-icon" href="../../img/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&family=Manrope:wght@400;500;600;700&display=swap">
  <link rel="stylesheet" href="../../styles.css?v=6">
  <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
  </script>
</head>
<body>
  <a class="skip-link" href="#content">Skip to content</a>
  <header class="site-header" id="inicio">
    <nav class="nav" aria-label="Main navigation">
      <a href="../../" class="brand" aria-label="Evans-Cajiao Law Firm – home">
        <img class="brand-logo" src="../../img/logo-96.png" alt="Evans-Cajiao Law Firm logo" width="56" height="56">
        <span class="brand-text">
          <span class="brand-small">Law Firm</span>
          <span class="brand-name">Evans-Cajiao</span>
        </span>
      </a>
      <button class="nav-burger" type="button" aria-expanded="false" aria-controls="menu" aria-label="Open menu"><span></span></button>
      <ul class="nav-links" id="menu">
        <li><a href="#services">Services</a></li>
        <li><a href="#faq">FAQ</a></li>
        <li><a href="../../" hreflang="es" lang="es" class="nav-lang">Español</a></li>
        <li><a href="#contact" class="nav-cta">Contact us</a></li>
      </ul>
    </nav>
    <nav class="breadcrumb" aria-label="Breadcrumb">
      <ol>
        <li><a href="../../">Home</a></li>
        <li aria-current="page">Panama residency</li>
      </ol>
    </nav>
    <div class="svc-hero">
      <div class="hero-copy">
        <p class="eyebrow">Immigration &amp; Residency · Panama City</p>
        <h1>Immigration lawyers <em>in Panama</em></h1>
        <p class="hero-lead">{e(EN["description"])}</p>
        <div class="hero-actions">
          <a class="btn btn-gold" href="{link}" target="_blank" rel="noopener">{WA_ICON} Ask about my residency</a>
          <a class="btn btn-ghost" href="tel:{TEL}">Call: +507 {TEL_VISIBLE}</a>
        </div>
        <ul class="hero-trust" aria-label="Credentials">
          <li><strong>20+</strong> years of combined experience</li>
          <li><strong>EN · ES</strong> bilingual service</li>
        </ul>
      </div>
      <div class="svc-media">
        <img src="../../img/servicios/migracion-1400.jpg" srcset="../../img/servicios/migracion-720.jpg 720w, ../../img/servicios/migracion-1400.jpg 1200w" sizes="(max-width: 960px) 100vw, 480px" alt="Travel documents, a pen and a globe on a desk, representing residency procedures" width="1200" height="675" fetchpriority="high">
      </div>
    </div>
  </header>

  <main id="content">
    <section class="section section-white" id="services">
      <div class="container svc-body">
        <div>
          <p class="section-intro" style="color: var(--text); max-width: none; font-size: 1.1rem;">{e(EN["intro"])}</p>

          <h2>How we can help</h2>
          <ul class="svc-list">
{servicios}
          </ul>

          <h2>When to contact us</h2>
          <ol class="svc-when">
{cuando}
          </ol>

          <h2 id="faq">Frequently asked questions</h2>
{faq}
        </div>

        <aside class="svc-aside" id="contact">
          <div class="aside-card">
            <h3>Let's talk about your case</h3>
            <p>Message us on WhatsApp or call our office. Monday to Friday, 8:00 a.m. – 5:00 p.m. (Panama time), in person or remotely.</p>
            <a class="btn btn-gold" href="{link}" target="_blank" rel="noopener">{WA_ICON} Message us on WhatsApp</a>
            <a class="btn btn-ghost" href="tel:{TEL}">Call: +507 {TEL_VISIBLE}</a>
          </div>
          <div class="aside-links">
            <h3>Our office</h3>
            <p style="font-family: var(--font-sans); font-size: .9rem; margin: 0;">Calle 51 Este y Calle Manuel María Icaza, Edificio Magna Corp., 5th floor, Office 505, Bella Vista, Panama City<br><a href="mailto:info@ejec.legal">info@ejec.legal</a></p>
          </div>
        </aside>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="container footer-inner">
      <div class="footer-id">
        <img src="../../img/logo-96.png" alt="" width="52" height="52" loading="lazy">
        <div>
          <p class="footer-brand">Estudio Jurídico Evans-Cajiao</p>
          <p class="footer-small">Ralph R. Evans · Bar No. 11557 &nbsp;|&nbsp; Gabriel Cajiao · Bar No. 19650</p>
        </div>
      </div>
      <nav aria-label="Footer"><a href="../../" lang="es">Sitio en español</a></nav>
    </div>
    <div class="container">
      <p class="disclaimer">The information on this website is general in nature and does not constitute legal advice. Sending a message does not create an attorney-client relationship. © <span id="year">2026</span> Estudio Jurídico Evans-Cajiao.</p>
    </div>
  </footer>
  <a class="wa-float" href="{link}" target="_blank" rel="noopener" aria-label="Message us on WhatsApp">
    {WA_ICON.replace('class="wa-icon" ', '')}
    <span class="wa-float-label">Message us on WhatsApp</span>
  </a>
  <nav class="mobile-bar" aria-label="Quick contact">
    <a class="mb-wa" href="{link}" target="_blank" rel="noopener">{WA_ICON.replace('class="wa-icon" ', '')} WhatsApp</a>
    <a class="mb-tel" href="tel:{TEL}">{TEL_ICON} Call</a>
  </nav>
  <script src="../../main.js?v=6" defer></script>
</body>
</html>
'''


def main():
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for s in SERVICIOS:
        carpeta = os.path.join(raiz, s["slug"])
        os.makedirs(carpeta, exist_ok=True)
        with open(os.path.join(carpeta, "index.html"), "w", encoding="utf-8") as f:
            f.write(pagina(s))
        print("✓", s["slug"] + "/index.html")
    os.makedirs(os.path.join(raiz, "en", "panama-residency"), exist_ok=True)
    with open(os.path.join(raiz, "en", "panama-residency", "index.html"), "w", encoding="utf-8") as f:
        f.write(pagina_en())
    print("✓ en/panama-residency/index.html")


if __name__ == "__main__":
    main()

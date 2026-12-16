# Estudio Jurídico Evans-Cajiao — Landing page

Sitio estático (HTML + CSS), listo para GitHub Pages.

## Archivos
| Archivo | Para qué sirve |
|---|---|
| `index.html` | La página (contenido, metadatos SEO y datos estructurados de Google) |
| `styles.css` | Diseño con la paleta institucional (navy, dorado, crema) |
| `img/` | Logo, ícono de pestaña y fotos de los abogados (falta `ralph-evans.jpg`) |
| `img/servicios/` | Fotos de cada área de práctica (generadas con Canva IA en azul marino y dorado) |
| `derecho-penal/`, `derecho-civil/`, … | Páginas individuales de cada servicio (para posicionar en Google) |
| `herramientas/generar_servicios.py` | Genera las páginas de servicio. Edite los textos ahí y ejecute `python3 herramientas/generar_servicios.py` |
| `main.js` | Menú móvil y año del pie de página |
| `404.html` | Página de error |
| `og-image.png` | Imagen que aparece al compartir el enlace en WhatsApp, Facebook, LinkedIn |
| `robots.txt`, `sitemap.xml` | Indican a Google qué indexar |

## Datos de contacto
WhatsApp +507 6086-5521 · Oficina +507 319-4532 · info@ejec.legal · Dominio: https://ejec.legal/
Oficina: Calle 51 Este y Calle Manuel María Icaza, Edificio Magna Corp., Piso 5, Oficina 505, Bella Vista, Panamá.

## Publicar en GitHub Pages
1. Crear un repositorio público en GitHub (p. ej. `estudio-evans-cajiao`).
2. Subir estos archivos a la rama `main`.
3. En el repositorio: **Settings → Pages → Source: Deploy from a branch → `main` / root**.
4. En unos minutos el sitio estará en `https://USUARIO.github.io/estudio-evans-cajiao/`.

## Para aparecer en Google
1. Registrar el sitio en **Google Search Console** y enviar `sitemap.xml`.
2. Crear o reclamar el **Perfil de Empresa en Google** (Google Maps) con la misma dirección y teléfono.
3. Conectar el dominio `ejec.legal`: en Settings → Pages → Custom domain escribir `ejec.legal`, y en el proveedor del dominio crear los registros DNS que GitHub indique (4 registros A apuntando a GitHub Pages).

## Al cambiar el diseño
Si modifica `styles.css` o `main.js`, suba el número `?v=6` a `?v=7` en `index.html`, `404.html` y `herramientas/generar_servicios.py` (y vuelva a generar las páginas), para que los navegadores carguen la versión nueva.

## Diseño (v4)

- Tipografías (Google Fonts): **Cormorant Garamond** para títulos y **Manrope** para textos.
- Portada: `img/portada/despacho-*.jpg` (Canva IA). Oficina y biblioteca: Unsplash.
- Retrato del Lic. Cajiao con fondo azul de marca (fondo quitado en Canva).
- Imagen para compartir `og-image.png` diseñada en Canva con el logo del Estudio.
- **Fotos de los socios:** `img/ralph-evans.jpg` y `img/gabriel-cajiao.jpg` (640×800), con fondo azul de marca hecho en Canva. Para cambiar una, reemplace el archivo con otro del mismo tamaño y nombre.

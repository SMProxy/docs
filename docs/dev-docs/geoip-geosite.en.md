# GeoIP / GeoSite

The geo‑based rules used by the tunnel live **inside the imported Xray config**; they resolve against `geoip.dat` / `geosite.dat` databases. The app ships bundled databases and can fetch **updated** ones from the `geoipurl` / `geositeurl` headers (supported on **iOS, Android and desktop**); a freshly downloaded database replaces the bundled one for the engine.

> Geo databases are one half of routing; the rules that use them come either from the Xray config inside the subscription or from a **routing profile** — see [Routing profiles](routing-profiles.md). Routing profiles are delivered through the `routing` / `autorouting` / `routing-update-url` headers or a `smproxy://routing/…` link.
>
> ⚠️ For **clickable links** the scheme is `smproxy://` (and the legacy `smartvpn://`) — the OS only delivers registered schemes, so `happ://routing/…` opens another app. Inside the `routing`/`autorouting` **headers**, however, the same commands are accepted with **any** scheme word (see [Routing profiles](routing-profiles.md)).

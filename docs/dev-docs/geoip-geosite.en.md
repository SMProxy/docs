# GeoIP / GeoSite

The Geo rules the tunnel uses live **inside the imported Xray config** and are resolved against the `geoip.dat` / `geosite.dat` databases. The app ships with built-in databases and can download **updated** ones from the `geoipurl` / `geositeurl` headers (supported on iOS, Android and desktop OSes); a freshly downloaded database replaces the built-in one for the engine.

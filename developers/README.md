# Developer documentation

Integration guide for subscription providers and panel developers: subscription formats, HTTP headers, deep links, routing profiles, WireGuard/AmneziaWG parameters and encrypted values. Everything SMProxy honors is listed here; nothing is gated — **all features are free**.

## Overview

SMProxy is a **free, cross‑platform client** for VLESS/Reality, VMess, Trojan, Shadowsocks, Socks, WireGuard, AmneziaWG, Hysteria 2 and TUIC v5, built on the Xray core. It ships **no servers** and provides **no VPN service** — the user imports a subscription (configuration) from a provider and connects. Available on iOS, iPadOS, macOS, Apple TV, Android, Android TV, Windows and Linux.

The app is a generic client (like Happ / V2Box): it just imports a configuration and connects. Everything below — branding, routing, expiry, statistics — is driven by what the **provider** sends in the subscription response and by the provider's account.

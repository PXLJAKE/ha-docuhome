# Privacy and security

Documentation of a smart home contains things that should not become public. DocuHome is careful by default.

## What is always hidden

Regardless of your settings, these are replaced with `•••`:

- user name and password inside an address, for example `http://user:password@…`
- secrets in the query part of an address, for example `?token=…`, `?api_key=…` or `?password=…`
- long tokens and keys, such as access tokens

## What is hidden by default

Three options are switched on by default and can be switched off in the [settings](configuration.md#hide-ip-mac-and-email-addresses):

- IP addresses (IPv4 and IPv6)
- MAC addresses
- email addresses

The overview of the documentation always says what was hidden, so a reader knows why `•••` appears.

!!! warning "Check before you share"
    Redaction works with patterns. It cannot know that the name of a device or an area is private. Read the document once before you publish it.

## Who can see the documentation

- The **panel** is only visible to administrators. The data is loaded over the signed-in connection to Home Assistant, and these requests are also restricted to administrators.
- The **files** are in `/config/docuhome/` and not in `/config/www/`. Home Assistant does not serve them over the web.

## No connections to the outside

DocuHome makes no network requests. It needs no cloud account, loads no fonts or scripts from other servers and sends no usage data. The downloaded HTML page is self-contained and works offline.

## Diagnostics

The diagnostics download of the integration only contains your DocuHome settings and numbers of the last run (time, reason, duration, counts, chapters, errors). It contains no names of devices and no addresses.

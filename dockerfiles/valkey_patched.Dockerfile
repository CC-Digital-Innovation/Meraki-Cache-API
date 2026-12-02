FROM valkey/valkey-bundle:9.2.0-alpine

# Patch alpine packages.
RUN apk update && apk upgrade --no-cache
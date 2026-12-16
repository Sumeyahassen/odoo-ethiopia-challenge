# syntax=docker/dockerfile:1
FROM odoo:18.0 AS dev

USER root
RUN apt-get update \
    && apt-get install -y --no-install-recommends postgresql-client fonts-noto-core \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt /tmp/requirements.txt
RUN pip3 install --no-cache-dir --break-system-packages -r /tmp/requirements.txt

USER odoo

# ---- Deployment image (Render). Last stage = default target ----
FROM dev AS render

USER root
COPY addons /mnt/extra-addons
COPY docker/entrypoint-render.sh /entrypoint-render.sh
RUN chmod +x /entrypoint-render.sh \
    && chown -R odoo:odoo /mnt/extra-addons

USER odoo
ENV WEYRA_ENV=render
EXPOSE 10000
ENTRYPOINT ["/entrypoint-render.sh"]

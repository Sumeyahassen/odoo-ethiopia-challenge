# EthioBottleNet

Distributed bottled-water delivery management system for Ethiopia, built on **Odoo 18**.

Designed for water factories (e.g. Gold, Top, Aquaddis) to manage:
- Sales orders
- Delivery orders
- Vehicles and drivers
- Multi-stop routes
- Delivery notes (PDF)
- Simple dashboards

## Features

- Delivery Orders with workflow: Draft → Assigned → In Transit → Delivered
- Create Delivery Order from confirmed Sales Order
- Vehicle and driver assignment
- Routes with ordered stops (shops)
- Customer / shop fields (Is Shop, City Zone)
- Product bottle size (0.3L – 20L jar)
- Vehicle capacity (bottles / crates)
- Driver Board (Assigned + In Transit)
- My Deliveries (for logged-in driver)
- Dashboard: analysis, today, by status
- Printable Delivery Note PDF
- Validation and status filters

## Tech stack

- Odoo 18
- Docker + Docker Compose
- PostgreSQL 16
- Custom modules:
  - `ethio_bottle_base`
  - `ethio_bottle_delivery`

## How to run

```bash
cd ethiobottlenet
docker compose up -d
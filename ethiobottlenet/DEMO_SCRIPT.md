# EthioBottleNet – Demo Script (5–8 minutes)

## 1. Introduction (30 sec)
- Project name: EthioBottleNet
- Problem: bottled water factories in Ethiopia distribute to many shops with weak tracking
- Solution: Odoo-based delivery management (orders, trucks, drivers, routes, PDF notes)

## 2. Master Data (1 min)
- Open a Shop contact → show Is Shop + City Zone
- Open a Product → show Bottle Size
- Open a Vehicle → show Capacity

## 3. Sales → Delivery (2 min)
- Open a confirmed Sales Order
- Click **Create Delivery Order**
- Show customer + products copied automatically
- Select Vehicle + Driver
- Click Assign → Start Transit → Mark Delivered

## 4. Print (30 sec)
- Click **Print Delivery Note**
- Show PDF (customer, products, signatures)

## 5. Routes (1 min)
- Open Routes → New
- Add 2–3 shop stops
- Confirm → Start → Done

## 6. Dashboard & Driver Board (1 min)
- Dashboard → Deliveries Analysis / In Transit / Delivered
- Operations → Driver Board (only Assigned + In Transit)

## 7. Close (30 sec)
- Summary: from sales to delivery to PDF proof
- Built with Odoo 18 + Docker
- Ready to extend (GPS, mobile app, multi-company)
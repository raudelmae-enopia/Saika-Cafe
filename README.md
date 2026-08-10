# ☕ Saika Cafe Self-Ordering Kiosk

A self-ordering kiosk system built with **Python**, **Flask**, and **SQLite**.

This project allows customers to browse the café menu, customize their orders, view the total price, and receive a queue number through a tablet interface. Staff can manage incoming orders using a separate dashboard with real-time queue updates.

---

## Showcase Video

Watch a demonstration of the Saika Cafe Self-Ordering Kiosk system in action:

<video src="static/showcase.mp4" controls width="100%"></video>

*If the video player doesn't display above, you can view the video file directly [here](static/showcase.mp4).*

---

## Features

### Customer Kiosk

- Browse menu by category
- Select beverage sizes
- Add items to cart
- View running total
- Confirm orders
- Receive a queue number
- Live queue display

### Staff Dashboard

- View incoming orders
- Update order status
- Manage the customer queue
- Real-time updates using Socket.IO

---

## Built With

- Python 3.12+
- Flask
- Flask-SQLAlchemy
- Flask-SocketIO
- SQLite
- HTML
- CSS
- JavaScript

---

## Project Structure

```text
application/
│
├── models/
├── routes/
├── services/
├── static/
│   ├── css/
│   ├── images/
│   └── showcase.mp4
├── templates/
│
├── main.py
├── database.py
├── config.py
└── seed.py

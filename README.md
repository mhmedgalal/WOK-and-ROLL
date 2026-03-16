# WOK&ROLL

## Description

A dynamic and responsive website for a food business specializing in delicious burgers, fried chicken, and noodles. The project features a clean UI and an organized backend for managing the menu.

## Tech Stack

- **Backend:** Python, Django
- **Frontend:** HTML, CSS
- **Database:** SQLite

## 🚧 Project Status: Work in Progress (Active)

* **Phase 1:** Models, Views, and UI (Completed ✅)
* **Phase 2:** Building the API using Django REST Framework (Currently working on it ⏳)

## Project Structure

```
WOK&ROLL/
├── accounts/          # User authentication and profile management
├── cart/              # Shopping cart functionality
├── home/              # Home page
├── menu/              # Menu items and details
├── orders/            # Order management
├── restaurant/        # Main Django project settings
├── static/            # CSS, JavaScript, and images
├── templates/         # HTML templates
├── media/             # User-uploaded media files
├── manage.py          # Django management script
├── db.sqlite3         # SQLite database
└── README.md          # Project documentation
```

## Features

- **User Authentication:** Secure login and registration system
- **Menu Management:** Browse and explore menu items with detailed information
- **Shopping Cart:** Add items to cart and manage quantities
- **Order Management:** Place and track orders
- **Responsive Design:** Mobile-friendly UI built with HTML and CSS
- **User Profiles:** Manage user profile information and preferences

## Installation & Setup

### Prerequisites

- Python 3.x
- pip (Python package manager)

### Steps

1. Clone the repository:
   ```bash
   git clone https://github.com/mhmedgalal/WOK-and-ROLL.git
   cd WOK-and-ROLL
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Apply migrations:
   ```bash
   python manage.py migrate
   ```

5. Create a superuser:
   ```bash
   python manage.py createsuperuser
   ```

6. Run the development server:
   ```bash
   python manage.py runserver
   ```

7. Access the application at `http://127.0.0.1:8000/`

## Admin Interface

Access the Django admin panel at `http://127.0.0.1:8000/admin/` using your superuser credentials.

## Future Enhancements

- Integration with payment gateway
- Order tracking system
- User reviews and ratings
- Advanced analytics dashboard
- Mobile application

## Contributing

Contributions are welcome! Feel free to fork this repository and submit pull requests.

## License

This project is open source and available under the MIT License.

## Contact

For inquiries or support, please reach out to the project maintainer.

---

**Last Updated:** March 2026

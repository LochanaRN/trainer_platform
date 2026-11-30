"""Database initialization and Phase 1 seed script."""

from app import create_app
from app.extensions import db
from app.models.user import User


def seed_initial_users() -> None:
    """Create initial Admin, Manager, and Trainer accounts if they do not exist."""
    seed_accounts = [
        {
            "username": "admin",
            "email": "admin@trainerhub.local",
            "full_name": "Platform Administrator",
            "role": "admin",
            "password": "Admin@12345",
            "is_active": True,
        },
        {
            "username": "manager",
            "email": "manager@trainerhub.local",
            "full_name": "Training Operations Manager",
            "role": "manager",
            "password": "Manager@12345",
            "is_active": True,
        },
        {
            "username": "trainer1",
            "email": "trainer1@trainerhub.local",
            "full_name": "Alex Rivera",
            "role": "trainer",
            "password": "Trainer@12345",
            "is_active": True,
        },
    ]

    created_count = 0
    for account in seed_accounts:
        existing = User.query.filter_by(username=account["username"]).first()
        if existing is None:
            user = User(
                username=account["username"],
                email=account["email"],
                full_name=account["full_name"],
                role=account["role"],
                is_active=account["is_active"],
            )
            user.set_password(account["password"])
            db.session.add(user)
            created_count += 1

    db.session.commit()
    print(f"Database initialized. Created {created_count} seed user(s).")


if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        db.create_all()
        seed_initial_users()

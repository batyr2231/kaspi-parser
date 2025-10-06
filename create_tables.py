from app.database import engine
from app.models import Base

print("Creating database tables...")

try:
    Base.metadata.create_all(bind=engine)
    print("Tables created successfully")
    print("\nCreated tables:")
    print("- products")
    
except Exception as e:
    print(f"Error creating tables: {e}")
    print("\nCheck:")
    print("1. PostgreSQL is running")
    print("2. Password in .env is correct")
    print("3. Database kaspi_parser exists")
import os
import django
import random
from datetime import date, timedelta
from decimal import Decimal
from django.contrib.auth.hashers import make_password

# Initialize Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'base.settings')
django.setup()

# Import models
from auth.models import Citizen, Kyc, KYCstatus
from administrative.models import AdministrativeDocument, DocumentType
from finance.models import Tax, TaxDue, TaxDueStatus
from helth.models import HealthInsuranceProvider, HealthInsurance, CoverageType, HealthInsuranceStatus
from housing.models import HousingApplication
from transport.models import Vehicle, TransportDue, VehicleStatus, TransportDueStatus

def run():
    print("[*] Clearing old mock data to start fresh...")
    Kyc.objects.all().delete()
    AdministrativeDocument.objects.all().delete()
    TaxDue.objects.all().delete()
    Tax.objects.all().delete()
    HealthInsurance.objects.all().delete()
    HealthInsuranceProvider.objects.all().delete()
    HousingApplication.objects.all().delete()
    TransportDue.objects.all().delete()
    Vehicle.objects.all().delete()
    Citizen.objects.all().delete()

    print("[*] Generating Mock Citizens...")
    citizens = []
    # Make a specific test user we can easily log into
    admin_citizen = Citizen.objects.create(
        first_name="Ahmed",
        last_name="Benali",
        birth_date=date(1990, 5, 20),
        birth_city="Algiers",
        birth_province="Algiers",
        birth_act_number="ACT-0001",
        id_number="123456789",
        phone_number="+213555123456",
        email="test@dzid.dz",
        password=make_password("password123"), # Standard test password
        status=KYCstatus.APPROVED
    )
    Kyc.objects.create(citizen=admin_citizen, status=KYCstatus.APPROVED)
    citizens.append(admin_citizen)

    # Make extra random users
    for i in range(2, 6):
        c = Citizen.objects.create(
            first_name=f"User{i}",
            last_name=f"Demo{i}",
            birth_date=date(1995, 1, i),
            birth_city="Oran",
            birth_province="Oran",
            birth_act_number=f"ACT-100{i}",
            id_number=f"199012345600{i}",
            phone_number=f"+21366600000{i}",
            email=f"user{i}@dzid.dz",
            password=make_password("password123"),
            status=random.choice([KYCstatus.PENDING, KYCstatus.APPROVED, KYCstatus.REJECTED])
        )
        Kyc.objects.create(citizen=c, status=c.status)
        citizens.append(c)

    print("[*] Generating System Tax Authorities & Health Providers...")
    tax1 = Tax.objects.create(name="Property Tax", name_arabic="الضريبة على العقار", rate="5%", effective_start_date=date(2020,1,1))
    tax2 = Tax.objects.create(name="Vehicle Tax", name_arabic="قسيمة السيارات", rate="Variable", effective_start_date=date(2020,1,1))
    
    prov1 = HealthInsuranceProvider.objects.create(name="CNAS", name_arabic="الصندوق الوطني للتأمينات الاجتماعية", contact_number="1234")
    prov2 = HealthInsuranceProvider.objects.create(name="CASNOS", name_arabic="صندوق الضمان الاجتماعي لغير الأجراء", contact_number="5678")
    
    print("[*] Generating Linked Activity (Docs, Finances, Housing) for all Citizens...")
    for c in citizens:
        # Administrative Documents
        for dt_val, dt_name in DocumentType.choices:
            if random.choice([True, False]):
                AdministrativeDocument.objects.create(
                    user=c, 
                    document_type=dt_val, 
                    issued_date=date.today() - timedelta(days=random.randint(10, 200)), 
                    expiration_date=date.today() + timedelta(days=random.randint(100, 365))
                )

        # Finance (Taxes)
        TaxDue.objects.create(citizen=c, tax=tax1, amount=Decimal("15000.00"), description="2025 Property Tax", due_date=date(2025, 12, 31), status=random.choice(TaxDueStatus.choices)[0])
        TaxDue.objects.create(citizen=c, tax=tax2, amount=Decimal("2000.00"), description="2025 Vehicle Vignette", due_date=date(2025, 3, 31), status=TaxDueStatus.PENDING)

        # Health Insurance
        HealthInsurance.objects.create(
            citizen=c, 
            provider=random.choice([prov1, prov2]), 
            policy_number=f"POL-{c.id}-99", 
            coverage_type=random.choice(CoverageType.choices)[0], 
            status=random.choice(HealthInsuranceStatus.choices)[0],
            enrollment_date=date(2022,1,1), 
            expiry_date=date(2026,1,1), 
            premium_amount=Decimal("0.00")
        )

        # Housing Applications
        HousingApplication.objects.create(
            user_id=c.id,
            dossier_number=f"LPP-{c.id}-2024",
            housing_formula='LPP',
            status=random.choice(['Registered', 'Under Review', 'Approved', 'Payment Due', 'Rejected'])
        )
        if c == admin_citizen: # Add a secondary app for the admin to see dynamic lists
            HousingApplication.objects.create(
                user_id=c.id,
                dossier_number=f"AADL-{c.id}-2025",
                housing_formula='AADL',
                status='Approved'
            )

        # Transport & Vehicles
        v = Vehicle.objects.create(
            owner=c, 
            registration_number=f"11111-{120 + c.id}-16", 
            make=random.choice(["Renault", "Peugeot", "Dacia"]), 
            model=random.choice(["Symbol", "208", "Logan"]), 
            year=random.choice([2019, 2021, 2023]), 
            color="White", 
            expiry_date=date(2030,1,1)
        )
        TransportDue.objects.create(
            citizen=c, 
            vehicle=v, 
            amount=Decimal("1000.00"), 
            description="Speeding Ticket (Radar)", 
            due_date=date.today() + timedelta(days=15), 
            status=TransportDueStatus.PENDING
        )

    print("\n[*] SUCCESS: Generated full mock database!")
    print("--------------------------------------------------")
    print("You can now test the platform with this primary user:")
    print("[Email]: test@dzid.dz")
    print("[Password]: password123")
    print("--------------------------------------------------")

if __name__ == '__main__':
    run()

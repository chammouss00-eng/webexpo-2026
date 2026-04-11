"""
Django management command: seed_data
Usage:
    python manage.py seed_data            # seed 8 citizens (default)
    python manage.py seed_data --count 20 # seed N extra citizens
    python manage.py seed_data --flush    # wipe DB first, then seed (default behaviour)
    python manage.py seed_data --no-flush # append without clearing first
"""

import random
import os
from datetime import date, timedelta
from decimal import Decimal

from django.contrib.auth.hashers import make_password
from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from django.conf import settings

from auth.models import Citizen, Kyc, KYCstatus, Notification
from administrative.models import AdministrativeDocument
from finance.models import Tax, TaxDue, TaxDueStatus
from helth.models import (HealthInsuranceProvider, HealthInsurance,
                          CoverageType, HealthInsuranceStatus)
from housing.models import HousingApplication
from transport.models import Vehicle, TransportDue, VehicleStatus, TransportDueStatus


# ─── Fixture data ────────────────────────────────────────────────────────────
FIRST_NAMES = ["Ahmed", "Karim", "Youcef", "Fatima", "Amina",
               "Nadia", "Omar", "Sofiane", "Rania", "Walid"]
LAST_NAMES  = ["Benali", "Bouzid", "Meziane", "Hadjadj", "Ouali",
               "Cherif", "Belkacem", "Saadi", "Khelil", "Mammeri"]
CITIES      = ["Algiers", "Oran", "Constantine", "Annaba",
               "Blida", "Setif", "Tlemcen", "Batna", "Bejaia", "Chlef"]
MAKES       = ["Renault", "Peugeot", "Dacia", "Volkswagen", "Toyota", "Hyundai"]
MODELS_MAP  = {
    "Renault":    ["Symbol", "Megane", "Clio"],
    "Peugeot":    ["208", "301", "508"],
    "Dacia":      ["Logan", "Sandero", "Duster"],
    "Volkswagen": ["Polo", "Golf", "Passat"],
    "Toyota":     ["Yaris", "Corolla", "Camry"],
    "Hyundai":    ["i10", "i20", "Tucson"],
}
COLORS = ["White", "Black", "Silver", "Red", "Blue", "Grey"]

NOTIF_TEMPLATES = [
    ("تمت الموافقة على ملف السكن",
     "تمت الموافقة على ملفك. يرجى التوجه لدفع الدفعة الاولى.",
     "success", "/housing/applications/"),
    ("تذكير: وثيقة تنتهي قريبا",
     "شهادة الاقامة ستنتهي خلال 30 يوما.",
     "warning", "/administrative/my-documents/"),
    ("مرحبا بك في منصة DziD",
     "تم تسجيل حسابك بنجاح.",
     "info", None),
    ("تم سداد ضريبة المركبة",
     "تم تسجيل دفعتك بنجاح.",
     "success", None),
    ("تنبيه: ضريبة متاخرة",
     "لديك مبلغ ضريبي متاخر. يرجى التسوية في اقرب وقت.",
     "alert", "/auth/dashboard/"),
]

TRANSPORT_DUE_TYPES = [
    ("مخالفة تجاوز السرعة",   Decimal("1000.00")),
    ("غرامة احترام الاشارة",  Decimal("2000.00")),
    ("رسوم تجديد الترخيص",    Decimal("3500.00")),
    ("مخالفة التوقف الممنوع", Decimal("500.00")),
]

HOUSING_FORMULAS = ['AADL', 'LPP', 'LPA', 'SOCIAL']
HOUSING_STATUSES = ['Registered', 'Under Review', 'Approved', 'Payment Due', 'Rejected']


# ─── Helpers ─────────────────────────────────────────────────────────────────
def _pick(choices):
    return random.choice(choices)[0]

def _rand_past(min_d=10, max_d=400):
    return date.today() - timedelta(days=random.randint(min_d, max_d))

def _rand_future(min_d=30, max_d=730):
    return date.today() + timedelta(days=random.randint(min_d, max_d))

def _create_dummy_file(name, content="Dummy content for testing purposes."):
    return ContentFile(content.encode('utf-8'), name=name)


# ─── Command ─────────────────────────────────────────────────────────────────
class Command(BaseCommand):
    help = "Seed the database with realistic Algerian mock data for all models."

    def add_arguments(self, parser):
        parser.add_argument(
            '--count', type=int, default=7,
            help='Number of extra random citizens to create (default: 7).'
        )
        parser.add_argument(
            '--no-flush', action='store_true', default=False,
            help='Do NOT wipe existing data before seeding.'
        )

    def handle(self, *args, **options):
        flush   = not options['no_flush']
        n_extra = options['count']

        if flush:
            self.stdout.write(self.style.WARNING("[1/6] Flushing existing data..."))
            
            # Delete physical files in media before flushing DB
            import shutil
            media_root = getattr(settings, 'MEDIA_ROOT', None)
            if media_root and os.path.exists(media_root):
                for item in os.listdir(media_root):
                    item_path = os.path.join(media_root, item)
                    try:
                        if os.path.isfile(item_path): os.unlink(item_path)
                        elif os.path.isdir(item_path): shutil.rmtree(item_path)
                    except Exception as e:
                        self.stdout.write(f"Error deleting {item_path}: {e}")

            Notification.objects.all().delete()
            Kyc.objects.all().delete()
            AdministrativeDocument.objects.all().delete()
            TaxDue.objects.all().delete()
            Tax.objects.all().delete()
            HealthInsurance.objects.all().delete()
            HealthInsuranceProvider.objects.all().delete()
            HousingApplication.objects.all().delete()
            TransportDue.objects.all().delete()
            Vehicle.objects.all().delete()
            # Citizen.objects.all().delete()
        else:
            self.stdout.write(self.style.NOTICE("[1/6] --no-flush: appending to existing data."))

        # ── Step 2: Citizens + KYC ───────────────────────────────────────────
        self.stdout.write("[2/6] Creating Citizens & KYC...")
        citizens = []
        used_ids    = set(Citizen.objects.values_list('id_number', flat=True))
        used_emails = set(Citizen.objects.values_list('email', flat=True))

        primary = Citizen.objects.filter(email="chammouss45@gmail.com").first()

        primary.first_name="Ahmed"
        primary.last_name="Benali"
        primary.birth_date=date(1990, 5, 20)
        primary.birth_city="Algiers"
        primary.birth_province="Alger"
        primary.birth_act_number="ACT-0001"
        primary.id_number="199005200101001"
        primary.phone_number="+213555123456"
        primary.status=KYCstatus.APPROVED
        primary.save()
        # Seed KYC with actual dummy file
        k_primary = Kyc.objects.create(citizen=primary, status=KYCstatus.APPROVED)
        k_primary.document.save('kyc_ahmed.pdf', _create_dummy_file('kyc_ahmed.pdf', "Official ID Scan for Ahmed"))
        
        used_ids.add(primary.id_number)
        used_emails.add(primary.email)
        citizens.append(primary)

        for i in range(1, n_extra + 1):
            fn, ln = random.choice(FIRST_NAMES), random.choice(LAST_NAMES)
            city = random.choice(CITIES)
            nin  = f"19{random.randint(70,99)}{random.randint(1,12):02d}{random.randint(1,28):02d}{random.randint(10,99)}{i:04d}"
            em   = f"{fn.lower()}{ln.lower()}{i}@dzid.dz"
            if nin in used_ids or em in used_emails:
                nin = f"20000000{i:06d}"
                em  = f"citizen_seed_{i}@dzid.dz"
            used_ids.add(nin); used_emails.add(em)
            ks = random.choice([KYCstatus.PENDING, KYCstatus.APPROVED, KYCstatus.REJECTED])
            c  = Citizen.objects.create(
                first_name=fn, last_name=ln,
                birth_date=date(random.randint(1970, 2000),
                                random.randint(1, 12), random.randint(1, 28)),
                birth_city=city, birth_province=city,
                birth_act_number=f"ACT-{i:04d}",
                id_number=nin, phone_number=f"+2136{random.randint(60000000,69999999)}",
                email=em, password=make_password("password123"),
                status=ks,
            )
            k = Kyc.objects.create(citizen=c, status=ks)
            if ks != KYCstatus.PENDING:
                k.document.save(f'kyc_{c.id}.pdf', _create_dummy_file(f'kyc_{c.id}.pdf', f"KYC Document for {c.first_name}"))
            citizens.append(c)

        # ── Step 3: System master records ────────────────────────────────────
        self.stdout.write("[3/6] Creating Tax & Health master records...")
        taxes = [
            Tax.objects.create(
                name="Property Tax", name_arabic="الضريبة على العقار",
                rate="5%", jurisdiction="national",
                effective_start_date=date(2020, 1, 1), status="active",
                description="Annual property tax on all real-estate owners.",
            ),
            Tax.objects.create(
                name="Vehicle Vignette", name_arabic="قسيمة المركبات",
                rate="Variable", jurisdiction="national",
                effective_start_date=date(2018, 1, 1), status="active",
                description="Annual road-tax sticker for vehicle registration.",
            ),
            Tax.objects.create(
                name="Business Activity Tax", name_arabic="الرسم على النشاط المهني",
                rate="2%", jurisdiction="local",
                effective_start_date=date(2015, 1, 1), status="active",
                description="Local tax on professional and commercial activities.",
            ),
        ]
        providers = [
            HealthInsuranceProvider.objects.create(
                name="CNAS", name_arabic="الصندوق الوطني للتامينات الاجتماعية",
                contact_number="021 23 45 67", email="contact@cnas.dz", status="active",
                description="National social insurance fund for salaried workers.",
            ),
            HealthInsuranceProvider.objects.create(
                name="CASNOS", name_arabic="صندوق الضمان الاجتماعي لغير الاجراء",
                contact_number="021 98 76 54", email="info@casnos.dz", status="active",
                description="Social security fund for non-salaried workers.",
            ),
        ]

        # ── Step 4: Per-citizen records ──────────────────────────────────────
        self.stdout.write(f"[4/6] Seeding per-citizen records for {len(citizens)} citizens...")
        for c in citizens:
            is_primary = (c == primary)

            # Administrative Documents — all 4 types
            for dt_val, _ in AdministrativeDocument.DocumentType.choices:
                if is_primary or random.choice([True, False]):
                    iss = _rand_past(10, 180)
                    doc = AdministrativeDocument.objects.create(
                        user=c, document_type=dt_val,
                        issued_date=iss,
                        expiration_date=iss + timedelta(days=random.choice([30, 90, 365])),
                        extra_metadata={"full_name": f"{c.first_name} {c.last_name}",
                                        "id_number": c.id_number},
                    )
                    # Seed with physical file
                    doc.document_file.save(f'{dt_val}_{c.id}.pdf', _create_dummy_file(f'{dt_val}_{c.id}.pdf', f"Official {dt_val} for {c.first_name} {c.last_name}"))

            # Tax Dues — one per tax
            for tax in taxes:
                TaxDue.objects.create(
                    citizen=c, tax=tax,
                    amount=Decimal(str(random.randint(1000, 50000))),
                    description=f"{tax.name} - 2025",
                    due_date=_rand_future(10, 180),
                    status=_pick(TaxDueStatus.choices),
                )

            # Health Insurance
            hi_s = HealthInsuranceStatus.ACTIVE if is_primary else _pick(HealthInsuranceStatus.choices)
            HealthInsurance.objects.create(
                citizen=c, provider=random.choice(providers),
                policy_number=f"POL-{c.id_number[:6]}-{random.randint(100,999)}",
                coverage_type=_pick(CoverageType.choices),
                status=hi_s,
                enrollment_date=_rand_past(200, 600),
                expiry_date=_rand_future(30, 730),
                premium_amount=Decimal("0.00"),
            )
            if is_primary:  # expired policy for variety
                HealthInsurance.objects.create(
                    citizen=c, provider=providers[1],
                    policy_number=f"POL-{c.id_number[:6]}-OLD",
                    coverage_type=CoverageType.BASIC,
                    status=HealthInsuranceStatus.EXPIRED,
                    enrollment_date=date(2019, 1, 1),
                    expiry_date=date(2021, 12, 31),
                    premium_amount=Decimal("0.00"),
                )

            # Housing Applications
            if is_primary:
                for formula in HOUSING_FORMULAS:
                    HousingApplication.objects.create(
                        user_id=c.id,
                        dossier_number=f"{formula}-{c.id}-{random.randint(2020,2025)}",
                        housing_formula=formula,
                        status=random.choice(HOUSING_STATUSES),
                        notes="ملف مكتمل" if random.choice([True, False]) else None,
                    )
            else:
                formula = random.choice(HOUSING_FORMULAS)
                HousingApplication.objects.create(
                    user_id=c.id,
                    dossier_number=f"{formula}-{c.id}-{random.randint(2020,2025)}",
                    housing_formula=formula,
                    status=random.choice(HOUSING_STATUSES),
                )

            # Vehicles (1-2 per citizen)
            vehicles = []
            for v_idx in range(2 if is_primary else random.randint(1, 2)):
                make  = random.choice(MAKES)
                model = random.choice(MODELS_MAP[make])
                reg   = f"{random.randint(10,99)}{random.randint(100,999)}-{c.id}{v_idx:02d}-{random.randint(1,58):02d}"
                v = Vehicle.objects.create(
                    owner=c, registration_number=reg,
                    make=make, model=model,
                    year=random.randint(2010, 2024),
                    color=random.choice(COLORS),
                    status=_pick(VehicleStatus.choices),
                    expiry_date=_rand_future(30, 730),
                )
                vehicles.append(v)

            # Transport Dues — one per vehicle
            for v in vehicles:
                desc, amount = random.choice(TRANSPORT_DUE_TYPES)
                st = _pick(TransportDueStatus.choices)
                TransportDue.objects.create(
                    citizen=c, vehicle=v,
                    amount=amount, description=desc,
                    due_date=_rand_future(5, 90),
                    paid_date=_rand_past(1, 60) if st == TransportDueStatus.PAID else None,
                    status=st,
                )

            # Notifications
            n_count = 4 if is_primary else random.randint(1, 3)
            for title, body, ntype, url in random.sample(
                    NOTIF_TEMPLATES, k=min(n_count, len(NOTIF_TEMPLATES))):
                Notification.objects.create(
                    citizen=c, title=title, body=body,
                    notif_type=ntype,
                    is_read=False if is_primary else random.choice([True, False]),
                    url=url,
                )

        # ── Step 5: Summary ──────────────────────────────────────────────────
        self.stdout.write("[5/6] Done.")
        self.stdout.write(self.style.SUCCESS("\n[6/6] Database seeded successfully!"))
        self.stdout.write("=" * 52)
        self.stdout.write(f"  Citizens          : {Citizen.objects.count()}")
        self.stdout.write(f"  KYC records       : {Kyc.objects.count()}")
        self.stdout.write(f"  Notifications     : {Notification.objects.count()}")
        self.stdout.write(f"  Admin Documents   : {AdministrativeDocument.objects.count()}")
        self.stdout.write(f"  Taxes             : {Tax.objects.count()}")
        self.stdout.write(f"  Tax Dues          : {TaxDue.objects.count()}")
        self.stdout.write(f"  Health Providers  : {HealthInsuranceProvider.objects.count()}")
        self.stdout.write(f"  Health Insurances : {HealthInsurance.objects.count()}")
        self.stdout.write(f"  Housing Apps      : {HousingApplication.objects.count()}")
        self.stdout.write(f"  Vehicles          : {Vehicle.objects.count()}")
        self.stdout.write(f"  Transport Dues    : {TransportDue.objects.count()}")
        self.stdout.write("=" * 52)
        self.stdout.write(self.style.SUCCESS("  Primary test account:"))
        self.stdout.write("  Email    : test@dzid.dz")
        self.stdout.write("  Password : password123")
        self.stdout.write("=" * 52)

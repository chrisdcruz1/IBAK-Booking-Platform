from django.db import models
from datetime import date
from datetime import datetime
from django.db.models.manager import Manager
from calendar import monthrange
import random
import string
# Create your models here.
    
class Registration(models.Model):
    NATIONALITY_CHOICES = [
        ('Afghanistan', 'Afghanistan'),
        ('Albania', 'Albania'),
        ('Algeria', 'Algeria'),
        ('Andorra', 'Andorra'),
        ('Angola', 'Angola'),
        ('Antigua and Barbuda', 'Antigua and Barbuda'),
        ('Argentina', 'Argentina'),
        ('Armenia', 'Armenia'),
        ('Australia', 'Australia'),
        ('Austria', 'Austria'),
        ('Azerbaijan', 'Azerbaijan'),
        ('Bahamas', 'Bahamas'),
        ('Bahrain', 'Bahrain'),
        ('Bangladesh', 'Bangladesh'),
        ('Barbados', 'Barbados'),
        ('Belarus', 'Belarus'),
        ('Belgium', 'Belgium'),
        ('Belize', 'Belize'),
        ('Benin', 'Benin'),
        ('Bhutan', 'Bhutan'),
        ('Bolivia', 'Bolivia'),
        ('Bosnia and Herzegovina', 'Bosnia and Herzegovina'),
        ('Botswana', 'Botswana'),
        ('Brazil', 'Brazil'),
        ('Brunei', 'Brunei'),
        ('Bulgaria', 'Bulgaria'),
        ('Burkina Faso', 'Burkina Faso'),
        ('Burundi', 'Burundi'),
        ('Cabo Verde', 'Cabo Verde'),
        ('Cambodia', 'Cambodia'),
        ('Cameroon', 'Cameroon'),
        ('Canada', 'Canada'),
        ('Central African Republic', 'Central African Republic'),
        ('Chad', 'Chad'),
        ('Chile', 'Chile'),
        ('China', 'China'),
        ('Colombia', 'Colombia'),
        ('Comoros', 'Comoros'),
        ('Congo, Democratic Republic of the', 'Congo, Democratic Republic of the'),
        ('Congo, Republic of the', 'Congo, Republic of the'),
        ('Costa Rica', 'Costa Rica'),
        ('Croatia', 'Croatia'),
        ('Cuba', 'Cuba'),
        ('Cyprus', 'Cyprus'),
        ('Czech Republic', 'Czech Republic'),
        ('Denmark', 'Denmark'),
        ('Djibouti', 'Djibouti'),
        ('Dominica', 'Dominica'),
        ('Dominican Republic', 'Dominican Republic'),
        ('Ecuador', 'Ecuador'),
        ('Egypt', 'Egypt'),
        ('El Salvador', 'El Salvador'),
        ('Equatorial Guinea', 'Equatorial Guinea'),
        ('Eritrea', 'Eritrea'),
        ('Estonia', 'Estonia'),
        ('Eswatini', 'Eswatini'),
        ('Ethiopia', 'Ethiopia'),
        ('Fiji', 'Fiji'),
        ('Finland', 'Finland'),
        ('France', 'France'),
        ('Gabon', 'Gabon'),
        ('Gambia', 'Gambia'),
        ('Georgia', 'Georgia'),
        ('Germany', 'Germany'),
        ('Ghana', 'Ghana'),
        ('Greece', 'Greece'),
        ('Grenada', 'Grenada'),
        ('Guatemala', 'Guatemala'),
        ('Guinea', 'Guinea'),
        ('Guinea-Bissau', 'Guinea-Bissau'),
        ('Guyana', 'Guyana'),
        ('Haiti', 'Haiti'),
        ('Honduras', 'Honduras'),
        ('Hungary', 'Hungary'),
        ('Iceland', 'Iceland'),
        ('India', 'India'),
        ('Indonesia', 'Indonesia'),
        ('Iran', 'Iran'),
        ('Iraq', 'Iraq'),
        ('Ireland', 'Ireland'),
        ('Israel', 'Israel'),
        ('Italy', 'Italy'),
        ('Jamaica', 'Jamaica'),
        ('Japan', 'Japan'),
        ('Jordan', 'Jordan'),
        ('Kazakhstan', 'Kazakhstan'),
        ('Kenya', 'Kenya'),
        ('Kiribati', 'Kiribati'),
        ('Korea, North', 'Korea, North'),
        ('Korea, South', 'Korea, South'),
        ('Kosovo', 'Kosovo'),
        ('Kuwait', 'Kuwait'),
        ('Kyrgyzstan', 'Kyrgyzstan'),
        ('Laos', 'Laos'),
        ('Latvia', 'Latvia'),
        ('Lebanon', 'Lebanon'),
        ('Lesotho', 'Lesotho'),
        ('Liberia', 'Liberia'),
        ('Libya', 'Libya'),
        ('Liechtenstein', 'Liechtenstein'),
        ('Lithuania', 'Lithuania'),
        ('Luxembourg', 'Luxembourg'),
        ('Madagascar', 'Madagascar'),
        ('Malawi', 'Malawi'),
        ('Malaysia', 'Malaysia'),
        ('Maldives', 'Maldives'),
        ('Mali', 'Mali'),
        ('Malta', 'Malta'),
        ('Marshall Islands', 'Marshall Islands'),
        ('Mauritania', 'Mauritania'),
        ('Mauritius', 'Mauritius'),
        ('Mexico', 'Mexico'),
        ('Micronesia', 'Micronesia'),
        ('Moldova', 'Moldova'),
        ('Monaco', 'Monaco'),
        ('Mongolia', 'Mongolia'),
        ('Montenegro', 'Montenegro'),
        ('Morocco', 'Morocco'),
        ('Mozambique', 'Mozambique'),
        ('Myanmar (Burma)', 'Myanmar (Burma)'),
        ('Namibia', 'Namibia'),
        ('Nauru', 'Nauru'),
        ('Nepal', 'Nepal'),
        ('Netherlands', 'Netherlands'),
        ('New Zealand', 'New Zealand'),
        ('Nicaragua', 'Nicaragua'),
        ('Niger', 'Niger'),
        ('Nigeria', 'Nigeria'),
        ('North Macedonia', 'North Macedonia'),
        ('Norway', 'Norway'),
        ('Oman', 'Oman'),
        ('Pakistan', 'Pakistan'),
        ('Palau', 'Palau'),
        ('Palestine', 'Palestine'),
        ('Panama', 'Panama'),
        ('Papua New Guinea', 'Papua New Guinea'),
        ('Paraguay', 'Paraguay'),
        ('Peru', 'Peru'),
        ('Philippines', 'Philippines'),
        ('Poland', 'Poland'),
        ('Portugal', 'Portugal'),
        ('Qatar', 'Qatar'),
        ('Romania', 'Romania'),
        ('Russia', 'Russia'),
        ('Rwanda', 'Rwanda'),
        ('Saint Kitts and Nevis', 'Saint Kitts and Nevis'),
        ('Saint Lucia', 'Saint Lucia'),
        ('Saint Vincent and the Grenadines', 'Saint Vincent and the Grenadines'),
        ('Samoa', 'Samoa'),
        ('San Marino', 'San Marino'),
        ('Sao Tome and Principe', 'Sao Tome and Principe'),
        ('Saudi Arabia', 'Saudi Arabia'),
        ('Senegal', 'Senegal'),
        ('Serbia', 'Serbia'),
        ('Seychelles', 'Seychelles'),
        ('Sierra Leone', 'Sierra Leone'),
        ('Singapore', 'Singapore'),
        ('Slovakia', 'Slovakia'),
        ('Slovenia', 'Slovenia'),
        ('Solomon Islands', 'Solomon Islands'),
        ('Somalia', 'Somalia'),
        ('South Africa', 'South Africa'),
        ('South Sudan', 'South Sudan'),
        ('Spain', 'Spain'),
        ('Sri Lanka', 'Sri Lanka'),
        ('Sudan', 'Sudan'),
        ('Suriname', 'Suriname'),
        ('Sweden', 'Sweden'),
        ('Switzerland', 'Switzerland'),
        ('Syria', 'Syria'),
        ('Taiwan', 'Taiwan'),
        ('Tajikistan', 'Tajikistan'),
        ('Tanzania', 'Tanzania'),
        ('Thailand', 'Thailand'),
        ('Timor-Leste', 'Timor-Leste'),
        ('Togo', 'Togo'),
        ('Tonga', 'Tonga'),
        ('Trinidad and Tobago', 'Trinidad and Tobago'),
        ('Tunisia', 'Tunisia'),
        ('Turkey', 'Turkey'),
        ('Turkmenistan', 'Turkmenistan'),
        ('Tuvalu', 'Tuvalu'),
        ('Uganda', 'Uganda'),
        ('Ukraine', 'Ukraine'),
        ('United Arab Emirates', 'United Arab Emirates'),
        ('United Kingdom', 'United Kingdom'),
        ('United States', 'United States'),
        ('Uruguay', 'Uruguay'),
        ('Uzbekistan', 'Uzbekistan'),
        ('Vanuatu', 'Vanuatu'),
        ('Vatican City', 'Vatican City'),
        ('Venezuela', 'Venezuela'),
        ('Vietnam', 'Vietnam'),
        ('Yemen', 'Yemen'),
        ('Zambia', 'Zambia'),
        ('Zimbabwe', 'Zimbabwe')
    ]

    AREA_CHOICES = [
        ('Adiliya', 'Adiliya'),
        ('Ali as-Salim suburb', 'Ali as-Salim suburb'),
        ('Bayān', 'Bayān'),
        ("Bi'di'", "Bi'di'"),
        ('Kuwait City', 'Kuwait City'),
        ('Dasmān', 'Dasmān'),
        ('Sharq', 'Sharq'),
        ('Dasma', 'Dasma'),
        ("Da'iya", "Da'iya"),
        ('Sawābir', 'Sawābir'),
        ('Mirgāb', 'Mirgāb'),
        ('Jibla', 'Jibla'),
        ('Salhiya', 'Salhiya'),
        ('Bneid il-Gār', 'Bneid il-Gār'),
        ('Keifan', 'Keifan'),
        ('Mansūriya', 'Mansūriya'),
        ('Abdullah as-Salim suburb', 'Abdullah as-Salim suburb'),
        ('Nuzha', 'Nuzha'),
        ("Faiha'", "Faiha'"),
        ('Shamiya', 'Shamiya'),
        ('Rawda', 'Rawda'),
        ('Khaldiya', 'Khaldiya'),
        ('Qadsiya', 'Qadsiya'),
        ('Qurtuba', 'Qurtuba'),
        ('Surra', 'Surra'),
        ('Yarmūk', 'Yarmūk'),
        ('Shuwaikh', 'Shuwaikh'),
        ('Rai', 'Rai'),
        ('Ghirnata', 'Ghirnata'),
        ('Sulaibikhat', 'Sulaibikhat'),
        ('Doha', 'Doha'),
        ('Nahdha', 'Nahdha'),
        ('Jabir al-Ahmad City', 'Jabir al-Ahmad City'),
        ('Qairawān', 'Qairawān'),
        ('Hawally', 'Hawally'),
        ('Farwaniyah', 'Farwaniyah'),
        ('Rumaithiya', 'Rumaithiya'),
        ('Jabriya', 'Jabriya'),
        ('Salmiya', 'Salmiya'),
        ('Mishrif', 'Mishrif'),
        ("Sha'ab", "Sha'ab"),
        ('Nigra', 'Nigra'),
        ('Salwa', 'Salwa'),
        ('Maidan Hawalli', 'Maidan Hawalli'),
        ('Mubarak aj-Jabir suburb', 'Mubarak aj-Jabir suburb'),
        ('South Surra', 'South Surra'),
        ('Hittin', 'Hittin'),
        ('Mubarak al-Kabeer', 'Mubarak al-Kabeer'),
        ('Adān', 'Adān'),
        ('Qurain', 'Qurain'),
        ('Qusūr', 'Qusūr'),
        ('Sabah as-Salim suburb', 'Sabah as-Salim suburb'),
        ('Misīla', 'Misīla'),
        ("Abu 'Fteira", "Abu 'Fteira"),
        ('Sabhān', 'Sabhān'),
        ('Fintās', 'Fintās'),
        ('Funaitīs', 'Funaitīs'),
        ('Ahmadi', 'Ahmadi'),
        ('Aqila', 'Aqila'),
        ('Zuhar', 'Zuhar'),
        ("Miqwa'", "Miqwa'"),
        ('Mahbula', 'Mahbula'),
        ('Rigga', 'Rigga'),
        ('Hadiya', 'Hadiya'),
        ('Abu Hulaifa', 'Abu Hulaifa'),
        ('Sabahiya', 'Sabahiya'),
        ('Mangaf', 'Mangaf'),
        ('Fahaheel', 'Fahaheel'),
        ('Wafra', 'Wafra'),
        ('Zoor', 'Zoor'),
        ('Khairan', 'Khairan'),
        ('Abdullah Port', 'Abdullah Port'),
        ('Agricultural Wafra', 'Agricultural Wafra'),
        ('Bneidar', 'Bneidar'),
        ("Jilei'a", "Jilei'a"),
        ('Jabir al-Ali Suburb', 'Jabir al-Ali Suburb'),
        ('Fahd al-Ahmad Suburb', 'Fahd al-Ahmad Suburb'),
        ("Shu'aiba", "Shu'aiba"),
        ('Sabah al-Ahmad City', 'Sabah al-Ahmad City'),
        ('Nuwaiseeb', 'Nuwaiseeb'),
        ('Khairan City', 'Khairan City'),
        ('Sabah al-Ahmad Nautical City', 'Sabah al-Ahmad Nautical City')
    ]

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),       
    ]

    BLOOD_CHOICES = [
        ('A+', 'A+'),
        ('B+', 'B+'),
        ('AB+', 'AB+'),
        ('O+', 'O+'),
        ('A-', 'A-'),
        ('B-', 'B-'),
        ('AB-', 'AB-'),
        ('O-', 'O-'),
    ]

    PERIOD_CHOICES = [
        ('Monthly', 'Monthly'),
        ('Quaterly', 'Quaterly'),
        ('Half Yearly', 'Half Yearly'),
        ('Annualy', 'Annualy'),
    ]

    MEMBERSHIP_CHOICES = [
        ('Patron', 'Patron'),
        ('Premium', 'Premium'),
        ('Premium Plus', 'Premium Plus'),
        ('Guest', 'Guest'),
        ('Sponsor', 'Sponsor')
    ]

    STATUS_CHOICES = [
        ('Active', 'Active'),
        ('Inactive', 'Inactive'),
    ]

    GRADE_CHOICES = [
        ('Lower Intermediate', 'Lower Intermediate'),
        ('Intermediate', 'Intermediate'),
        ('Advance', 'Advance'),
        ('Professional', 'Professional'),
    ]

    def get_future_frequencies():
        current_month = datetime.now().month
        frequencies = [
            ('January', 'January'),
            ('February', 'February'),
            ('March', 'March'),
            ('April', 'April'),
            ('May', 'May'),
            ('June', 'June'),
            ('July', 'July'),
            ('August', 'August'),
            ('September', 'September'),
            ('October', 'October'),
            ('November', 'November'),
            ('December', 'December'),
            ('January-March', 'January-March'),
            ('April-June', 'April-June'),
            ('July-September', 'July-September'),
            ('October-December', 'October-December'),
            ('January-June', 'January-June'),
            ('July-December', 'July-December'),
            ('January-December', 'January-December')
        ]
        future_frequencies = []
        for freq in frequencies:
            if '-' in freq[0]:
                months = freq[0].split('-')
                start_month = datetime.strptime(months[0], '%B').month
                if start_month >= current_month:
                    future_frequencies.append(freq)
            else:
                month = datetime.strptime(freq[0], '%B').month
                if month >= current_month:
                    future_frequencies.append(freq)
        return future_frequencies

    FREQUENCY_CHOICES = get_future_frequencies()
    
    first_name=models.CharField(max_length=100)
    last_name=models.CharField(max_length=100)
    nationality=models.CharField(max_length=100, choices=NATIONALITY_CHOICES)
    area=models.CharField(max_length=100, choices=AREA_CHOICES)
    gender=models.CharField(max_length=100, choices=GENDER_CHOICES)
    address=models.CharField(max_length=100, blank=True)
    profile_pic=models.ImageField(upload_to='pics', blank=True)
    passport=models.ImageField(upload_to='pics', blank=True)
    civil_id=models.ImageField(upload_to='pics', blank=True)
    dob=models.DateField(blank=True)
    civil_id_number=models.CharField(max_length=20, blank=True)
    passport_number=models.CharField(max_length=20, blank=True)
    email_primary=models.CharField(max_length=200, blank=True)
    email_alternate=models.CharField(max_length=200, blank=True)
    mobile_number=models.BigIntegerField(blank=True)
    mobile_number_alternate=models.BigIntegerField(blank=True)
    whatsapp_number=models.BigIntegerField(null=True, blank=True)
    blood_group=models.CharField(max_length=100, choices=BLOOD_CHOICES)
    payment_period=models.CharField(max_length=100, choices=PERIOD_CHOICES)  
    occupation=models.CharField(max_length=100, blank=True)
    membership_type=models.CharField(max_length=100, choices=MEMBERSHIP_CHOICES, blank=True)  
    date_created = models.DateField(default=date.today)
    approve = models.BooleanField(default=False)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES)
    grade = models.CharField(max_length=50, choices=GRADE_CHOICES, default='lower intermediate')
    expiry = models.CharField(max_length=50, null=True)
    frequency = models.CharField(max_length=50, choices=FREQUENCY_CHOICES, blank=True)
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=50, blank=True)

    def save(self, *args, **kwargs):
        if not self.username:
            self.username = self.generate_random_username()
        if not self.password:
            self.password = self.generate_random_password()
        super().save(*args, **kwargs)

    def generate_random_username(self):
        random_string = '@'+''.join(random.choices(string.ascii_letters + string.digits, k=5))
        return f"{self.first_name.lower()}{random_string}"

    def generate_random_password(self):
        return ''.join(random.choices(string.ascii_letters + string.digits, k=12))

    def name(self):
        return f"{self.first_name} {self.last_name}"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    def update_expiry_and_status(self):
        if self.frequency:
            today = date.today()
            current_year = today.year
            
            print(f"Updating expiry and status for frequency: {self.frequency}")  # Debugging statement
            
            if self.frequency == 'January':
                self.expiry = f"{current_year}-01-{monthrange(current_year, 1)[1]}"
            elif self.frequency == 'February':
                self.expiry = f"{current_year}-02-{monthrange(current_year, 2)[1]}"
            elif self.frequency == 'March':
                self.expiry = f"{current_year}-03-{monthrange(current_year, 3)[1]}"
            elif self.frequency == 'April':
                self.expiry = f"{current_year}-04-{monthrange(current_year, 4)[1]}"
            elif self.frequency == 'May':
                self.expiry = f"{current_year}-05-{monthrange(current_year, 5)[1]}"
            elif self.frequency == 'June':
                self.expiry = f"{current_year}-06-{monthrange(current_year, 6)[1]}"
            elif self.frequency == 'July':
                self.expiry = f"{current_year}-07-{monthrange(current_year, 7)[1]}"
            elif self.frequency == 'August':
                self.expiry = f"{current_year}-08-{monthrange(current_year, 8)[1]}"
            elif self.frequency == 'September':
                self.expiry = f"{current_year}-09-{monthrange(current_year, 9)[1]}"
            elif self.frequency == 'October':
                self.expiry = f"{current_year}-10-{monthrange(current_year, 10)[1]}"
            elif self.frequency == 'November':
                self.expiry = f"{current_year}-11-{monthrange(current_year, 11)[1]}"
            elif self.frequency == 'December':
                self.expiry = f"{current_year}-12-{monthrange(current_year, 12)[1]}"
            elif self.frequency == 'January-March':
                self.expiry = f"{current_year}-03-{monthrange(current_year, 3)[1]}"
            elif self.frequency == 'April-June':
                self.expiry = f"{current_year}-06-{monthrange(current_year, 6)[1]}"
            elif self.frequency == 'July-September':
                self.expiry = f"{current_year}-09-{monthrange(current_year, 9)[1]}"
            elif self.frequency == 'October-December':
                self.expiry = f"{current_year}-12-{monthrange(current_year, 12)[1]}"
            elif self.frequency == 'January-June':
                self.expiry = f"{current_year}-06-{monthrange(current_year, 6)[1]}"
            elif self.frequency == 'July-December':
                self.expiry = f"{current_year}-12-{monthrange(current_year, 12)[1]}"
            elif self.frequency == 'January-December':
                self.expiry = f"{current_year}-12-{monthrange(current_year, 12)[1]}"
            
            # Update status based on expiry
            expiry_date = date.fromisoformat(self.expiry) if self.expiry else None
            # expiry_date = datetime.strptime(self.expiry, '%Y-%m-%d').date() if self.expiry else None
            if expiry_date > today:
                self.status = 'Active'
            else:
                self.status = 'Inactive'
            
            print(f"Set expiry to: {self.expiry}")  # Debugging statement
            print(f"Set status to: {self.status}")  # Debugging statement

class MemberManager(Manager):
    def get_queryset(self):
        return super().get_queryset().filter(approve=True)    

class Member(Registration):
    objects = MemberManager()

    def name(self):
        return f"{self.first_name} {self.last_name}"
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        proxy = True


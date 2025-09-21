from django.db import models
import uuid
import datetime
from django.core.validators import (
    MinValueValidator, 
    MaxValueValidator, 
    RegexValidator,
    EmailValidator
)

def generate_application_id():
    return f'APP{datetime.datetime.now().strftime("%Y%m%d%H%M%S")}'

# Create your models here.
class Student(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other')
    ]
    
    CATEGORY_CHOICES = [
        ('GEN', 'General'),
        ('OBC', 'OBC'),
        ('SC', 'SC'),
        ('ST', 'ST'),
        ('EWS', 'EWS'),
        ('OTHER', 'Other')
    ]
    
    APPLICATION_STATUS = [
        ('PENDING', 'Pending'),
        ('UNDER_REVIEW', 'Under Review'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected')
    ]

    # Basic Information
    application_id = models.CharField(max_length=20, unique=True, default=generate_application_id, editable=False)
    application_status = models.CharField(max_length=20, choices=APPLICATION_STATUS, default='PENDING')
    date_applied = models.DateTimeField(auto_now_add=True)
    
    # Personal Information
    name = models.CharField(max_length=100, help_text="Full name as per documents")
    email = models.EmailField(unique=True, validators=[EmailValidator()])
    dob = models.DateField(help_text="Date of Birth")
    age = models.IntegerField(validators=[MinValueValidator(15), MaxValueValidator(70)])
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES)
    
    # Contact Information
    phone_regex = RegexValidator(
        regex=r'^\+?1?\d{9,15}$',
        message="Phone number must be entered in format: '+999999999'. Up to 15 digits allowed."
    )
    mobile = models.CharField(validators=[phone_regex], max_length=17)
    alt_mobile = models.CharField(validators=[phone_regex], max_length=17, blank=True, null=True)
    
    # Address Information
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=6, validators=[
        RegexValidator(r'^\d{6}$', message="Pincode must be 6 digits")
    ])
    
    # Educational Information
    previous_institute = models.CharField(max_length=200, help_text="Name of last attended institution")
    last_qualification = models.CharField(max_length=100, help_text="e.g., 12th, Diploma, Graduation")
    percentage = models.DecimalField(
        max_digits=5, 
        decimal_places=2,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Percentage or CGPA (if CGPA, convert to percentage)"
    )
    passing_year = models.IntegerField(
        validators=[MinValueValidator(1990), MaxValueValidator(2030)],
        help_text="Year of passing last qualification"
    )
    
    # Program Details
    desired_program = models.CharField(max_length=100, help_text="e.g., B.Tech, M.Tech, BBA")
    desired_course = models.CharField(max_length=100, help_text="e.g., Computer Science, Mechanical")
    
    # Documents
    photo = models.ImageField(
        upload_to='student_photos/%Y/%m/',
        help_text="Upload recent passport size photograph"
    )
    aadhar_last4 = models.CharField(
        max_length=4,
        validators=[RegexValidator(r'^\d{4}$', message="Please enter last 4 digits of Aadhar")],
        help_text="Last 4 digits of Aadhar number"
    )
    
    # System Fields
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['application_id']),
            models.Index(fields=['email']),
            models.Index(fields=['mobile']),
        ]

    def __str__(self):
        return f"{self.name} ({self.application_id})"

    def get_full_name(self):
        return self.name

    def get_application_status(self):
        return dict(self.APPLICATION_STATUS)[self.application_status]

    def to_dict(self):
        return {
            'application_id': self.application_id,
            'name': self.name,
            'email': self.email,
            'dob': self.dob.isoformat() if self.dob else None,
            'age': self.age,
            'gender': self.get_gender_display(),
            'category': self.get_category_display(),
            'mobile': self.mobile,
            'alt_mobile': self.alt_mobile,
            'address': self.address,
            'city': self.city,
            'state': self.state,
            'pincode': self.pincode,
            'previous_institute': self.previous_institute,
            'last_qualification': self.last_qualification,
            'percentage': float(self.percentage),
            'passing_year': self.passing_year,
            'desired_program': self.desired_program,
            'desired_course': self.desired_course,
            'photo': self.photo.url if self.photo else None,
            'application_status': self.get_application_status(),
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
class Visit(models.Model):
    id = models.CharField(max_length=50, primary_key=True, default=uuid.uuid4, editable=False)
    uid = models.CharField(max_length=50)
    name = models.CharField(max_length=100, null=False, blank=False)
    mobno = models.CharField(max_length=15, null=False, blank=False)
    dob = models.CharField(max_length=100, null=True, blank=True)# org to dob
    idt = models.CharField(max_length=50, null=False, blank=False)
    idno = models.CharField(max_length=20, null=False, blank=False)
    program = models.CharField(max_length=100, null=True, blank=True)#deptt to program
    course = models.CharField(max_length=100, null=True, blank=True)#design to course
    rcode = models.CharField(max_length=20, null=True, blank=True)
    gndr = models.CharField(max_length=20, null=False, blank=False)
    age = models.IntegerField(null=False, blank=False)
    
   
    def to_dict(self):
        result = {}
        for field in self._meta.fields:
            value = getattr(self, field.name)
            if isinstance(value, uuid.UUID):
                result[field.name] = str(value)
            elif isinstance(value, (datetime.datetime, datetime.date)):
                result[field.name] = value.isoformat()  # Converts to string like '2025-06-13T23:59:59'
            else:
                result[field.name] = value
        return result
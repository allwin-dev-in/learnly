# Learnly | Learning Management System

# Project Overview



<!-- 
## TECHNICAL REQUIREMENTS
- Python
- Django
- Django REST Framework
- MySQL- Database
- JWT Authentication using Simple JWT
- Token Authentication
- Django ORM
- Model Serializers
- APIView or Generic Views
- Custom User Model
- Custom AUthentication -->

---

# Application Structure

    Sr.No       AppName         Responsibility
    ------------------------------------------------------------
    1           accounts        User Registration,Authentication
    2           courses         Category,Course,Module,Lessons


# Database Models

## ***accounts***
1. Custom User Model - extend from Abstract User.  

```
Additional fields:

    Fields          Data Type           Constraints
    ----------------------------------------------------
    Phone           CharField(12)       Unique,Required
    Role            CharField(Choices-  Required
                              Student,
                              Trainer
                             )  
```

2. Trainer_Profile_Model
```
    Fields          Data Type           Constraints
    ---------------------------------------------------
    Id              AutoField           Primary Key
    first_name      CharField           First Name
    last_name       CharField           Last Name
    qualification   CharField           Trainer Qualification
    linkedin_url    UrlField            Linkenin Profile URL
    user_id         AutoField           OneToOne(User)

```
3. Student_Profile_Model
```
    Fields          Data Type           Constraints
    ---------------------------------------------------
    Id              AutoField           Primary Key
    skills          CharField           Student skills
    qualification   CharField           Student Qualification
    passoutyear     CharField           Student Pass out year
    githuburl       UrlField            Student Git Hub Url
    linkedurl       UrlField            Student Linkedin Url
    user_id         AutoField           OneToOne(User)
    
```

## ***courses***

4. Courses Model 
```
    Fields          Data Type           Constraints
    ---------------------------------------------------
    Id              AutoField           Primary Key
    Title           CharField           Course Title
    Description     TextField           Course Description
    Category        CharField           Course Category
    Trainer         AutoField           FK(Trainer_Profile)
    Duration        CharField           Course Duration
    Language        CharField           Course Language
    Price           Decimal             Course Price
    Created_by      AutoField           FK(User)
    Created_at      AutoField           Auto_add_now=True
    Updated_at      AutoField           Auto_now=True
```
---
---
<!-- ---
- Courses Model 
```
    Fields          Data Type           Constraints
    ---------------------------------------------------
    Id              AutoField           Primary Key
    Title           CharField           Course Title
    Description     TextField           Course Description
    Duration        CharField           Course Duration
    Language        CharField           Course Language
    Price           Decimal             Course Price
    Cover_Picture   ImageField          Cover Image
    Created_by      AutoField           FK(User)
    Created_at      AutoField           Auto_add_now=True
    Updated_at      AutoField           Auto_now=True -->
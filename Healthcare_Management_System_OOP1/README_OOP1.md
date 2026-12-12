# Healthcare Management System — OOP 1 GitHub Submission

**Course:** Object-Oriented Programming 1  
**Application:** Python desktop application with PyQt6  
**Database:** PostgreSQL  
**Project:** Healthcare Management System
**class:** DIT 1102 group 10(sahr moses Geavo,Emanie Beckly,kadiatu bintu kamara,Tara s kamara,Patrick johnson)

## Overview
This submission contains the HCMS desktop application, Python source, SQL integration layer, and a dedicated `models/` package demonstrating the OOP concepts required for the OOP 1 coursework. The healthcare application is an academic prototype.

## Features in the current application
- Login with password hashing.
- Dashboard summary.
- CRUD screens for patients, doctors, appointments, medical records, prescription headers, laboratory requests, inventory and invoice headers.
- PostgreSQL connectivity through `psycopg2`.

## OOP evidence
The dedicated OOP examples are in `models/people.py`:
- **Classes and objects:** `Person`, `Patient`, `Employee`, `Doctor`, `Receptionist`.
- **Abstraction:** `Person` and `Employee` are abstract classes with abstract methods.
- **Encapsulation:** `_phone` is accessed through a property with a setter.
- **Inheritance:** `Patient` inherits `Person`; `Doctor` and `Receptionist` inherit `Employee`, which inherits `Person`.
- **Overriding:** subclasses implement `get_profile_type()`.
- **`super()`:** subclasses call parent constructors.
- **Polymorphism:** `profile_summary()` calls the same method on different person objects.
- **Lists and dictionaries:** `profile_summary()` accepts a list and returns dictionaries.

Run the OOP demonstration tests with `python -m unittest tests.test_oop_models -v` (or `python -m unittest discover -s tests -v`).

## Setup
Follow `README.md` for PostgreSQL setup, `.env` configuration, administrator creation and launching the PyQt6 app. Never upload `.env`, credentials, `.venv`, or real patient data.

## DPG and responsible development
- **Open licensing:** add a licence only if the group/lecturer has selected one and has permission to apply it.
- **Data extraction:** collect only the data required for the coursework demonstration.
- **Privacy and applicable laws:** use synthetic records; do not upload real patient information or credentials.
- **Clear ownership:** identify group members and their contributions in the repository and report.
- **Do no harm:** this is not a certified clinical system and must not be used for diagnosis, treatment or real patient care.


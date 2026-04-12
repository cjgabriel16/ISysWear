# Admin Panel Full Setup TODO (MySQL Workbench)

- [ ] 1. Fix adminpanel/views.py syntax error and add scaled_count for reports chart
- [ ] 2. Install mysqlclient: `pip install mysqlclient`
- [ ] 3. MySQL Workbench: Connect (localhost:3306, root/zxCvbn_m16**) → Create/Verify DB `dbIsyswear` (utf8mb4)
- [ ] 4. `python manage.py makemigrations`
- [ ] 5. `python manage.py migrate`
- [ ] 6. `python manage.py createsuperuser`
- [ ] 7. `python manage.py runserver` → Test http://127.0.0.1:8000/panel/login/ → dashboard/users/reports
- [ ] 8. Mark complete: attempt_completion

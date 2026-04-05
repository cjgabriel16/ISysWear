# Task: Make /panel/orders/8/update/ work with notifications

## Steps:
- [x] 1. Update adminpanel/views.py: enhance update_order_status for GET/POST + email notification
- [x] 2. Create templates/adminpanel/order_update.html edit form
- [x] 3. Verify Order 8 exists (shell/admin) - Run `python manage.py shell` manually if needed
- [x] 4. Test: runserver, login admin, visit URL, update, check console email

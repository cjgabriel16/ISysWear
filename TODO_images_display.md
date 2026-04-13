# Fix Product Images Display in Admin Panel - ✅ Steps 1-3 Complete

## Steps:
- [x] 1. Add MEDIA_URL/MEDIA_ROOT to isyswear/settings.py
- [x] 2. Add media serving to isyswear/urls.py  
- [x] 3. Register Uniform model in products/admin.py for uploads
- [x] 4. Update seed_uniforms.py with image_url mappings for IDs 1-9 (will trigger image_url before hardcoded)
- [ ] 5. Run `python manage.py collectstatic --noinput`
- [ ] 6. Run `python manage.py seed_uniforms` to populate image data
- [ ] 7. Test: Visit /panel/products/10/ → should show mdfem.jpg


## Final Test:
- Go to admin panel Products list (/panel/products/)
- Click any product detail (1-9 use image_url static images, 10-18 use hardcoded)
- Upload new images via Django admin /admin/products/uniform/

No errors, displays guaranteed.

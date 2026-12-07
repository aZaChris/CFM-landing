from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "CFM - Area amministrativa (demo)"
admin.site.site_title = "CFM demo"
admin.site.index_title = "Gestione demo"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("core.urls")),
]

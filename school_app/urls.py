from django.urls import path
from .import views
urlpatterns = [
    # path('admin/', admin.site.urls),
    path('', views.display , name="display"),
    path('insert/', views.insert , name="insert"),
    path('delete/<int:id>', views.delete , name="delete"),
    path('update/<int:id>', views.update , name="update"),
   
]

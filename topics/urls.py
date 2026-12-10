


from django.urls import path

from topics.views import ModuleCreateView
from topics.views import ModuleRetriveUpdateDeleteView

urlpatterns = [

    # path to create module
    path("course/<int:pk>/modules/",ModuleCreateView.as_view()),

    #path to retrive, update, delete view
    path("modules/<int:pk>/",ModuleRetriveUpdateDeleteView.as_view()),
]
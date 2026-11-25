

from django.urls import path

from course.views import CourseListView
from course.views import CourseCreateView
from course.views import CourseRetriveView
from course.views import CourseUpdateDeleteView

urlpatterns = {
                path("course/list/",CourseListView.as_view()),
                path("course/add/",CourseCreateView.as_view()),
                path("course/<int:pk>/retrive/",CourseRetriveView.as_view()),
                path("course/<int:pk>/updatedelete/",CourseUpdateDeleteView.as_view())

}



from wagtail.admin.viewsets.pages import PageListingViewSet

from .models import ResumePage


class ResumePageListingViewSet(PageListingViewSet):
    icon = "briefcase"
    menu_label = "Resumes"
    add_to_admin_menu = True
    model = ResumePage

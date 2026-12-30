from django.db import models
from wagtail.admin.panels import FieldPanel
from wagtail_resume.models import BaseResumePage

from wagtail.images import get_image_model_string


class ResumePage(BaseResumePage):
    photo_new = models.ForeignKey(
        get_image_model_string(), null=True, blank=True, on_delete=models.SET_NULL, related_name="+"
    )

    content_panels = BaseResumePage.content_panels + [
        FieldPanel("photo_new"),
    ]

    template = "resume/resume_page.html"

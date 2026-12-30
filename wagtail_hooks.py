from wagtail import hooks

from .viewsets import ResumePageListingViewSet


@hooks.register("register_icons")
def register_icons(icons):
    return icons + [
        'resume/icons/briefcase.svg',
    ]


resume_page_listing_viewset = ResumePageListingViewSet("resume_pages")


@hooks.register("register_admin_viewset")
def register_resume_page_listing_viewset():
    return resume_page_listing_viewset

try:
    from django.db import models
except Exception:
    # Lightweight stubs for environments without Django (e.g., static analysis)
    class _StubField:
        def __init__(self, *args, **kwargs): pass
    class CharField(_StubField): pass
    class DateTimeField(_StubField): pass
    class ImageField(_StubField): pass
    class ForeignKey(_StubField):
        def __init__(self, to, on_delete=None, related_name=None, *args, **kwargs): pass
    class Model: pass
    class models:
        Model = Model
        CharField = CharField
        DateTimeField = DateTimeField
        ImageField = ImageField
        ForeignKey = ForeignKey

class Crop(models.Model):
    name = models.CharField(max_length=100)
    variety = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.variety})"


class Scan(models.Model):
    crop = models.ForeignKey(Crop, on_delete=models.CASCADE, related_name="scans")
    image = models.ImageField(upload_to='scans/')
    prediction = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Scan of {self.crop.name} at {self.created_at}"

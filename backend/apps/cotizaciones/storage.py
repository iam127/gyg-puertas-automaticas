import os
import cloudinary
import cloudinary.uploader
from cloudinary_storage.storage import RawMediaCloudinaryStorage


class PublicRawCloudinaryStorage(RawMediaCloudinaryStorage):

    def _save(self, name, content):
        name = self._normalise_name(name)
        name = self._prepend_prefix(name)
        folder = os.path.dirname(name)
        filename = os.path.basename(name)

        options = {
            'public_id': filename,
            'resource_type': 'raw',
            'type': 'upload',
            'tags': self.TAG,
            'eager': [],
            'eager_async': False,
        }
        if folder:
            options['folder'] = folder

        try:
            content.seek(0)
        except Exception:
            pass

        file_data = content.read() if hasattr(content, 'read') else content
        cloudinary.uploader.upload(file_data, **options)
        return name

    def _get_url(self, name):
        name = self._prepend_prefix(name)
        cloudinary_resource = cloudinary.CloudinaryResource(
            name,
            resource_type='raw',
            type='upload',
        )
        return cloudinary_resource.url
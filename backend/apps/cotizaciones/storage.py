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
        }
        if folder:
            options['folder'] = folder

        content.seek(0)
        file_bytes = content.read()

        cloudinary.uploader.upload(file_bytes, **options)
        return name

    def _get_url(self, name):
        name = self._prepend_prefix(name)
        cloudinary_resource = cloudinary.CloudinaryResource(
            name,
            resource_type='raw',
            type='upload',
        )
        return cloudinary_resource.url
import os
import cloudinary
import cloudinary.uploader
from cloudinary_storage.storage import RawMediaCloudinaryStorage


class PublicRawCloudinaryStorage(RawMediaCloudinaryStorage):

    def _upload(self, name, content):
        options = {
            'use_filename': True,
            'resource_type': 'raw',
            'type': 'upload',
            'tags': self.TAG,
        }
        folder = os.path.dirname(name)
        if folder:
            options['folder'] = folder
        return cloudinary.uploader.upload(content, **options)

    def _get_url(self, name):
        name = self._prepend_prefix(name)
        cloudinary_resource = cloudinary.CloudinaryResource(
            name,
            default_resource_type='raw',
            default_type='upload',
        )
        return cloudinary_resource.url
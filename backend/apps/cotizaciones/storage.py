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
        
        # Leer el contenido y subirlo como bytes
        content.seek(0)
        file_bytes = content.read()
        
        result = cloudinary.uploader.upload(file_bytes, **options)
        return result

    def _get_url(self, name):
        name = self._prepend_prefix(name)
        cloudinary_resource = cloudinary.CloudinaryResource(
            name,
            resource_type='raw',
            type='upload',
        )
        return cloudinary_resource.url
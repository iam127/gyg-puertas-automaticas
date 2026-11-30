from cloudinary_storage.storage import RawMediaCloudinaryStorage


class PublicRawCloudinaryStorage(RawMediaCloudinaryStorage):
    def _save(self, name, content):
        self.options['type'] = 'upload'
        return super()._save(name, content)
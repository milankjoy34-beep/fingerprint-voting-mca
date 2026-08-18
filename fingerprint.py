class VirtualFingerprintAdapter:
    def verify(self, fingerprint_id):
        try: return int(fingerprint_id)
        except (TypeError,ValueError): return None
fingerprint_adapter=VirtualFingerprintAdapter()

class HashTable:
    def __init__(self,capacity = 8 , max_load = 0.75):
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0
        self._max_load = max_load

    def _index(self,key):
        return hash(key)%len(self._buckets)

    def put(self,key,val):
        bucket = self._buckets[self._index(key)]
        for i, (k, _) in enumerate(bucket):
            if k==key:
                bucket[i] = (key,val)
                return 

        bucket.append((key,val))
        self._size += 1
        if self._size/len(self._buckets) > self._max_load:
            self._resize()

    def get(self,key,default=None):
        bucket = self._buckets[self._index(key)]
        for k, v in bucket:
            if k == key:
                return v
        return default

    def delete(self, key):                      # O(1) average
        bucket = self._buckets[self._index(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self._size -= 1
                return True
        return False

    def _resize(self):                          # O(n), but rare: amortized O(1)
        old_buckets = self._buckets
        self._buckets = [[] for _ in range(len(old_buckets) * 2)]
        for bucket in old_buckets:
            for k, v in bucket:                 # indexes change, so re-insert everything
                self._buckets[self._index(k)].append((k, v))

    def keys(self):
        return [k for bucket in self._buckets for k, _ in bucket]

    def __contains__(self, key):
        bucket = self._buckets[self._index(key)]
        return any(k == key for k, _ in bucket)

    def __getitem__(self, key):
        bucket = self._buckets[self._index(key)]
        for k, v in bucket:
            if k == key:
                return v
        raise KeyError(key)

    def __setitem__(self, key, value):
        self.put(key, value)

    def __len__(self):
        return self._size
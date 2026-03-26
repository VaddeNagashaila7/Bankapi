from typing import List, Any


class Paginator:
    @staticmethod
    def paginate(data: List[Any], page: int = 1, size: int = 10):
        """
        Basic pagination for list data.
        """
        page = max(page, 1)
        size = max(size, 1)

        start = (page - 1) * size
        end = start + size

        return {
            "page": page,
            "size": size,
            "total": len(data),
            "items": data[start:end]
        }
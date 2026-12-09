
"""Bỏ mọi bài của một ca sĩ khỏi danh sách phát: danh sách liên kết đơn, mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI - CA_SĨ"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class ArtistPlaylist:
    def __init__(self):
        self.head = None    # bài đầu danh sách phát
        self.tail = None    # bài cuối danh sách phát
        self.size = 0       # số bài

    def _normalize_artist(self, artist):
        return artist.strip().title()

    def add_song(self, code, title, artist):
        """Thêm một bài vào cuối danh sách phát."""
        code = code.strip().upper()
        title = title.strip()
        artist = self._normalize_artist(artist)

        song = f"{code} - {title} - {artist}"
        node = Node(song)

        if self.head is None:
            self.head = node
            self.tail = node
        else:
            # Nối node mới vào sau node cuối
            self.tail.next = node
            self.tail = node

        self.size += 1
        return "Đã thêm: " + song

    def count_by_artist(self, artist):
        """Đếm số bài của một ca sĩ."""
        artist = self._normalize_artist(artist)
        count = 0
        current = self.head

        while current is not None:
            song_artist = current.value.split(" - ")[2]

            if song_artist == artist:
                count += 1

            current = current.next

        return count

    def remove_by_artist(self, artist):
        """Bỏ mọi bài của một ca sĩ."""
        artist = self._normalize_artist(artist)
        count = 0

        current = self.head
        previous = None

        while current is not None:
            # Lưu node tiếp theo trước khi thay đổi liên kết
            next_node = current.next
            song_artist = current.value.split(" - ")[2]

            if song_artist == artist:
                # Nếu xóa node đầu thì cập nhật head
                if previous is None:
                    self.head = next_node
                else:
                    # Bỏ qua node hiện tại
                    previous.next = next_node

                # Nếu xóa node cuối thì cập nhật tail
                if current is self.tail:
                    self.tail = previous

                self.size -= 1
                count += 1

                # Không tiến previous vì node tiếp theo chưa được kiểm tra
                current = next_node

            else:
                # Giữ node hiện tại và chuyển sang node tiếp theo
                previous = current
                current = next_node

        # Đảm bảo trạng thái danh sách sau khi xóa
        if self.head is None:
            self.tail = None
        elif self.tail is not None:
            self.tail.next = None

        if count == 0:
            return f"Không có bài nào của {artist}."

        return f"Đã bỏ {count} bài của {artist}."

    def to_lines(self):
        """Trả về danh sách các dòng hiển thị."""
        if self.head is None:
            return ["Danh sách phát đang trống."]

        lines = []
        current = self.head
        index = 1

        while current is not None:
            lines.append(f"{index}. {current.value}")
            index += 1
            current = current.next

        return lines


if __name__ == "__main__":
    playlist = ArtistPlaylist()
    print(playlist.add_song("ZM001", "Bình minh trên phố", "Hoàng Lan"))
    print(playlist.add_song("  zm002 ", " Mưa đêm ", "  hoàng lan "))
    print(playlist.add_song("ZM003", "Đường về nhà", "Minh Khôi"))
    print(playlist.add_song("ZM004", "Phố cũ", "Hoàng Lan"))
    print(playlist.add_song("ZM005", "Gió qua thềm", "Thu An"))
    print(playlist.add_song("ZM006", "Ngày nắng", "Thu An"))
    print("Số bài của Hoàng Lan:", playlist.count_by_artist(" HOÀNG LAN "))
    print(playlist.remove_by_artist("hoàng lan"))

    for line in playlist.to_lines():
        print(line)

    print(playlist.remove_by_artist("Hoàng Lan"))
    print(playlist.remove_by_artist("Thu An"))
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)
    print(playlist.add_song("ZM007", "Đêm thành phố", "Minh Khôi"))
    print(playlist.remove_by_artist("minh khôi"))

    for line in playlist.to_lines():
        print(line)
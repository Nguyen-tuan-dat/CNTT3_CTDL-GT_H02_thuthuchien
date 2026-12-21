"""Câu 3 & Câu 4: Quản lý yêu cầu hỗ trợ với chức năng Hoàn tác / Làm lại."""


class QuanLyYeuCau:
    def __init__(self):
        self.ds_yeu_cau = []
        self._lich_su = []
        self._lam_lai = []

    def them_yeu_cau(self, ma):
        """Thêm mã yêu cầu vào cuối danh sách và ghi vào lịch sử."""
        self.ds_yeu_cau.append(ma)
        self._lich_su.append(("them", ma))
        # HOAN_THIEN (Câu 4c: xoá lịch sử làm lại khi có thao tác mới)
        self._lam_lai.clear()
        return True

    def xoa_yeu_cau(self, ma):
        # HOAN_THIEN (Câu 3b & Câu 4c)
        for i, item in enumerate(self.ds_yeu_cau):
            if item == ma:
                self.ds_yeu_cau.pop(i)
                self._lich_su.append("Xoa", ma, i)
                self._lam_lai.clear()
                return True
            return False

    def hoan_tac(self):
        # HOAN_THIEN (Câu 3c & Câu 4a)
        if not self._lich_su:
            return None
        action = self._lich_su.pop()
        loai = action[0]
        ma = action[1]
        if loai == "them":
            self.ds_yeu_cau.pop()
        elif loai == "xoa":
            vi_tri = action[2]
            self.ds_yeu_cau.insert(vi_tri, ma)
        self._lam_lai.append(action)
        return ma

    def lam_lai(self):
        # HOAN_THIEN (Câu 4b)
        if not self._lam_lai:
            return None
        action = self._lam_lai.pop()
        loai = action[0]
        ma = action[1]
        if loai == "them":
            self.ds_yeu_cau.append(ma)
        elif loai == "xoa":
            vi_tri = action[2]
            self.ds_yeu_cau.pop(vi_tri)
        self._lich_su.append(action)
        return ma

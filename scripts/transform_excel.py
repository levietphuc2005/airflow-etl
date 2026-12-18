from pathlib import Path
import pandas as pd


def _clean_text_cols(df: pd.DataFrame, cols: list[str]) -> pd.DataFrame:
    for col in cols:
        if col in df.columns:
            df[col] = df[col].apply(lambda v: v.strip() if isinstance(v, str) else v)
    return df

#chuan hoa du lieu so
def _to_numeric_clean(series: pd.Series) -> pd.Series:
    if series.dtype == object:
        cleaned = (
            series.astype(str)
            .str.replace("\u00a0", "", regex=False)
            .str.replace(",", "", regex=False)
            .str.strip()
        )
        return pd.to_numeric(cleaned, errors="coerce")
    return pd.to_numeric(series, errors="coerce")


def prepare_data(data_dir: Path) -> dict[str, pd.DataFrame]:
    kpi_path = data_dir / "KPI Template.xlsx"
    model_path = data_dir / "Modeling and DAX.xlsx"

    df_kpi = pd.read_excel(kpi_path)
    df_kpi.columns = [str(c).strip() for c in df_kpi.columns]
    df_kpi = df_kpi.rename(columns={"Năm": "NAM", "Chi nhánh": "CHI_NHANH", "KPI": "KPI"})
    df_kpi = _clean_text_cols(df_kpi, ["CHI_NHANH"])
    df_kpi["NAM"] = _to_numeric_clean(df_kpi["NAM"]).astype("Int64")
    df_kpi["KPI"] = _to_numeric_clean(df_kpi["KPI"])
    #xu ly trung lap
    df_kpi = (
        df_kpi.dropna(subset=["NAM", "CHI_NHANH", "KPI"])
        .drop_duplicates(subset=["NAM", "CHI_NHANH"])[["NAM", "CHI_NHANH", "KPI"]]
    )

    #bang khach hang
    df_kh = pd.read_excel(model_path, sheet_name="Khách hàng")
    df_kh.columns = [str(c).strip() for c in df_kh.columns]
    df_kh = df_kh.rename(columns={"Mã KH": "MA_KH", "Khách hàng": "KHACH_HANG"})[
        ["MA_KH", "KHACH_HANG"]
    ]
    df_kh = (
        _clean_text_cols(df_kh, ["MA_KH", "KHACH_HANG"])
        .dropna(subset=["MA_KH", "KHACH_HANG"])
        .drop_duplicates(subset=["MA_KH"])
    )
    #bang san pham
    df_sp = pd.read_excel(model_path, sheet_name="Sản phẩm")
    df_sp.columns = [str(c).strip() for c in df_sp.columns]
    df_sp = df_sp.rename(
        columns={
            "Mã Sản phẩm": "MA_SAN_PHAM",
            "Sản phẩm": "SAN_PHAM",
            "Nhóm sản phẩm": "NHOM_SAN_PHAM",
        }
    )[["MA_SAN_PHAM", "SAN_PHAM", "NHOM_SAN_PHAM"]]
    df_sp = (
        _clean_text_cols(df_sp, ["MA_SAN_PHAM", "SAN_PHAM", "NHOM_SAN_PHAM"])
        .dropna(subset=["MA_SAN_PHAM", "SAN_PHAM", "NHOM_SAN_PHAM"])
        .drop_duplicates(subset=["MA_SAN_PHAM"])
    )


    #bang nhan vien
    df_nv = pd.read_excel(model_path, sheet_name="Nhân viên")
    df_nv.columns = [str(c).strip() for c in df_nv.columns]
    df_nv = df_nv.rename(
        columns={"Mã nhân viên bán": "MA_NHAN_VIEN", "Nhân viên bán": "NHAN_VIEN_BAN"}
    )[["MA_NHAN_VIEN", "NHAN_VIEN_BAN"]]
    df_nv = (
        _clean_text_cols(df_nv, ["MA_NHAN_VIEN", "NHAN_VIEN_BAN"])
        .dropna(subset=["MA_NHAN_VIEN", "NHAN_VIEN_BAN"])
        .drop_duplicates(subset=["MA_NHAN_VIEN"])
    )

    #bang chi nhanh
    df_cn = pd.read_excel(model_path, sheet_name="Chi nhánh")
    df_cn.columns = [str(c).strip() for c in df_cn.columns]
    df_cn = df_cn.rename(
        columns={
            "Mã chi nhánh": "MA_CHI_NHANH",
            "Tên chi nhánh": "TEN_CHI_NHANH",
            "Tỉnh thành phố": "TINH_THANH_PHO",
        }
    )[["MA_CHI_NHANH", "TEN_CHI_NHANH", "TINH_THANH_PHO"]]
    df_cn = (
        _clean_text_cols(df_cn, ["MA_CHI_NHANH", "TEN_CHI_NHANH", "TINH_THANH_PHO"])
        .dropna(subset=["MA_CHI_NHANH", "TEN_CHI_NHANH", "TINH_THANH_PHO"])
        .drop_duplicates(subset=["MA_CHI_NHANH"])
    )

    #bang ban hang
    df_bh = pd.read_excel(model_path, sheet_name="Dữ liệu bán hàng")
    df_bh.columns = [str(c).strip() for c in df_bh.columns]
    df_bh = df_bh.rename(
        columns={
            "Ngày hạch toán": "NGAY_HACH_TOAN",
            "Đơn hàng": "DON_HANG",
            "Mã KH": "MA_KH",
            "Mã Sản Phẩm": "MA_SAN_PHAM",
            "Mã Sản phẩm": "MA_SAN_PHAM",
            "Số lượng bán": "SO_LUONG",
            "Đơn giá": "DON_GIA",
            "Doanh thu": "DOANH_THU",
            "Giá vốn hàng hóa": "GIA_VON",
            "Mã nhân viên bán": "MA_NHAN_VIEN",
            "Mã Chi nhánh": "MA_CHI_NHANH",
            "Mã chi nhánh": "MA_CHI_NHANH",
        }
    )[
        [
            "NGAY_HACH_TOAN",
            "DON_HANG",
            "MA_KH",
            "MA_SAN_PHAM",
            "SO_LUONG",
            "DON_GIA",
            "DOANH_THU",
            "GIA_VON",
            "MA_NHAN_VIEN",
            "MA_CHI_NHANH",
        ]
    ]
    df_bh = _clean_text_cols(
        df_bh, ["DON_HANG", "MA_KH", "MA_SAN_PHAM", "MA_NHAN_VIEN", "MA_CHI_NHANH"]
    )
    df_bh["NGAY_HACH_TOAN"] = pd.to_datetime(
        df_bh["NGAY_HACH_TOAN"], dayfirst=True, errors="coerce"
    ).dt.date
    for col in ["SO_LUONG", "DON_GIA", "DOANH_THU", "GIA_VON"]:
        df_bh[col] = _to_numeric_clean(df_bh[col])

    return {
        "KPI_TEMPLATE": df_kpi,
        "DIM_KHACH_HANG": df_kh,
        "DIM_SAN_PHAM": df_sp,
        "DIM_NHAN_VIEN": df_nv,
        "DIM_CHI_NHANH": df_cn,
        "FACT_BAN_HANG": df_bh,
    }
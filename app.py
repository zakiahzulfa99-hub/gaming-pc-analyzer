"""Project Akhir Arsitektur dan Organisasi Komputer - Studi Kasus: Komputer Gaming."""
import streamlit as st

st.set_page_config(page_title="Gaming PC Analyzer", layout="wide")

# ================= TEMA PINK UNGU =================
st.markdown("""
<style>
.stApp {background: linear-gradient(135deg, #ffe3f1, #eadcff); color: #4a235a;}
[data-testid="stSidebar"] {background: linear-gradient(180deg, #ffc2e2, #d6b8ff);}
[data-testid="stHeader"] {background: transparent;}
h1, h2, h3 {color: #8e2a9e !important;}
h1::after {content: " 🐱💖";}
h2::before {content: "🌷 ";}
h3::before {content: "💜 ";}
[data-testid="stMetric"] {background: white; border: 2px solid #f4a6d7; border-radius: 18px; padding: 12px;}
.stProgress [role="progressbar"] > div > div {background: #b84fd0 !important;}
</style>
<div style="text-align:center; font-size:26px;">🐱 🌸 💗 🐈 🎀 💜 😻 🌷 🐾</div>
""", unsafe_allow_html=True)

# ================= DATA SIMULASI (harga dan skor bukan data nyata) =================
CPU = {
    "Intel Core i3-12100F": {"core": 4, "thread": 8, "clock": "3.3 - 4.3 GHz", "arsitektur": "x86-64 (Alder Lake)",
                             "l1": "80 KB per core", "l2": "5 MB", "l3": "12 MB", "ram": "DDR4", "pcie": "PCIe 4.0",
                             "skor": 60, "harga": 1_300_000, "mobo": 1_500_000},
    "AMD Ryzen 5 5600": {"core": 6, "thread": 12, "clock": "3.5 - 4.4 GHz", "arsitektur": "x86-64 (Zen 3)",
                         "l1": "64 KB per core", "l2": "3 MB", "l3": "32 MB", "ram": "DDR4", "pcie": "PCIe 4.0",
                         "skor": 80, "harga": 1_800_000, "mobo": 1_300_000},
    "Intel Core i5-12400F": {"core": 6, "thread": 12, "clock": "2.5 - 4.4 GHz", "arsitektur": "x86-64 (Alder Lake)",
                             "l1": "80 KB per core", "l2": "7.5 MB", "l3": "18 MB", "ram": "DDR4", "pcie": "PCIe 4.0",
                             "skor": 85, "harga": 2_000_000, "mobo": 1_500_000},
    "AMD Ryzen 7 7700": {"core": 8, "thread": 16, "clock": "3.8 - 5.3 GHz", "arsitektur": "x86-64 (Zen 4)",
                         "l1": "64 KB per core", "l2": "8 MB", "l3": "32 MB", "ram": "DDR5", "pcie": "PCIe 5.0",
                         "skor": 125, "harga": 4_500_000, "mobo": 2_500_000},
}
GPU = {
    "GTX 1650 4GB": {"skor": 35, "harga": 2_300_000},
    "RTX 4060 8GB": {"skor": 75, "harga": 5_000_000},
    "RTX 4070 Super 12GB": {"skor": 125, "harga": 10_500_000},
}
RAM = {8: {"DDR4": 350_000, "DDR5": 500_000},
       16: {"DDR4": 650_000, "DDR5": 900_000},
       32: {"DDR4": 1_200_000, "DDR5": 1_700_000}}
STORAGE = {
    "HDD SATA 1TB": {"jenis": "HDD", "kapasitas": 1000, "kecepatan": 150, "bus": "SATA III", "harga": 600_000},
    "SSD SATA 500GB": {"jenis": "SSD SATA", "kapasitas": 500, "kecepatan": 550, "bus": "SATA III", "harga": 600_000},
    "SSD NVMe 1TB": {"jenis": "SSD NVMe", "kapasitas": 1000, "kecepatan": 3500, "bus": "PCIe (M.2)", "harga": 1_100_000},
    "SSD NVMe 2TB": {"jenis": "SSD NVMe", "kapasitas": 2000, "kecepatan": 7000, "bus": "PCIe (M.2)", "harga": 2_500_000},
}
BIAYA_LAIN = 1_500_000  # PSU, casing, pendingin

WORKLOAD = {
    "Esports 1080p (Valorant, Dota 2)": {"core": 4, "ram": 8, "gpu": 35, "storage": 500,
                                         "ket": "Butuh FPS tinggi dan stabil, beban utama di CPU."},
    "Game AAA 1080p": {"core": 6, "ram": 16, "gpu": 75, "storage": 1000,
                       "ket": "Grafis berat, beban utama di GPU dan RAM."},
    "Game AAA 1440p + Streaming": {"core": 8, "ram": 32, "gpu": 125, "storage": 2000,
                                   "ket": "Gaming dan encoding berjalan bersamaan."},
}

ALTERNATIF = {
    "A - Hemat": ("AMD Ryzen 5 5600", "GTX 1650 4GB", 16, "SSD NVMe 1TB"),
    "B - Seimbang": ("Intel Core i5-12400F", "RTX 4060 8GB", 16, "SSD NVMe 1TB"),
    "C - Performa": ("AMD Ryzen 7 7700", "RTX 4070 Super 12GB", 32, "SSD NVMe 2TB"),
}

SKENARIO = {  # CPU, RAM, Storage I/O dari soal; GPU adalah data tambahan
    "Ringan": {"CPU": 20, "RAM": 30, "Storage I/O": 15, "GPU": 25},
    "Sedang": {"CPU": 65, "RAM": 75, "Storage I/O": 50, "GPU": 72},
    "Berat": {"CPU": 95, "RAM": 90, "Storage I/O": 88, "GPU": 97},
}

PENJELASAN = {
    "CPU": {"penyebab": "Logika game, physics, dan proses background melebihi kemampuan core/thread.",
            "dampak": "FPS turun tiba-tiba (stutter) dan GPU menunggu data dari CPU.",
            "saran": "Tutup aplikasi background atau pakai CPU dengan core dan clock lebih tinggi."},
    "RAM": {"penyebab": "Data game dan aplikasi lain hampir memenuhi kapasitas RAM.",
            "dampak": "Terjadi paging ke storage sehingga game patah-patah.",
            "saran": "Tambah kapasitas RAM dan gunakan konfigurasi dual channel."},
    "Storage I/O": {"penyebab": "Banyak aset game dibaca/ditulis melebihi kecepatan storage.",
                    "dampak": "Loading lama dan tekstur terlambat muncul.",
                    "saran": "Gunakan SSD NVMe."},
    "GPU": {"penyebab": "Resolusi dan pengaturan grafis terlalu berat untuk GPU.",
            "dampak": "FPS rendah. Pada game, GPU tinggi masih wajar jika FPS sesuai target.",
            "saran": "Turunkan setting grafis atau pakai GPU yang lebih kuat."},
}


# ================= FUNGSI =================
def rupiah(angka):
    return "Rp" + f"{angka:,.0f}".replace(",", ".")


def status(persen):
    if persen >= 85:
        return "Critical"
    elif persen >= 70:
        return "Warning"
    return "Normal"


def buat_konfigurasi(cpu, gpu, ram, storage):
    info = CPU[cpu]
    biaya = (info["harga"] + info["mobo"] + GPU[gpu]["harga"] + RAM[ram][info["ram"]]
             + STORAGE[storage]["harga"] + BIAYA_LAIN)
    return {"cpu": cpu, "gpu": gpu, "ram": ram, "storage": storage, "biaya": biaya}


def kapasitas(k):
    """Nilai kemampuan tiap komponen untuk simulasi proyeksi beban."""
    return {"CPU": CPU[k["cpu"]]["skor"], "RAM": k["ram"],
            "Storage I/O": STORAGE[k["storage"]]["kecepatan"], "GPU": GPU[k["gpu"]]["skor"]}


def proyeksi(beban, awal, baru):
    """Beban baru = beban awal x (kemampuan awal / kemampuan baru), maksimal 100%."""
    lama, ganti = kapasitas(awal), kapasitas(baru)
    return {nama: min(100, round(nilai * lama[nama] / ganti[nama])) for nama, nilai in beban.items()}


def memenuhi(k, butuh):
    return (CPU[k["cpu"]]["core"] >= butuh["core"] and k["ram"] >= butuh["ram"]
            and GPU[k["gpu"]]["skor"] >= butuh["gpu"]
            and STORAGE[k["storage"]]["kapasitas"] >= butuh["storage"])


def tampil_status(nama, persen):
    teks = f"{nama}: {persen}% - {status(persen)}"
    if persen >= 85:
        st.error(teks + " (potensi bottleneck)")
    elif persen >= 70:
        st.warning(teks)
    else:
        st.success(teks)


def tampil_metrik(beban):
    for kolom, (nama, nilai) in zip(st.columns(len(beban)), beban.items()):
        kolom.metric(nama, f"{nilai}%")
        kolom.progress(nilai)
        kolom.caption(status(nilai))


def tampil_grafik(beban):
    st.bar_chart({"Komponen": list(beban), "Penggunaan (%)": list(beban.values())},
                 x="Komponen", y="Penggunaan (%)", color="#c44fc9")


def isi_skenario():
    """Mengisi slider sesuai skenario yang dipilih."""
    pilihan = st.session_state["skenario"]
    if pilihan in SKENARIO:
        for nama, nilai in SKENARIO[pilihan].items():
            st.session_state[nama] = nilai


# ================= SIDEBAR =================
if "CPU" not in st.session_state:
    st.session_state.update(SKENARIO["Sedang"])

sb = st.sidebar
sb.title("GAMING PC ANALYZER")
sb.subheader("Identitas mahasiswa")
nama = sb.text_input("Nama", "Zulfa Zakiah Zulaikha")
nim = sb.text_input("NIM", "261011400184")
kelas = sb.text_input("Kelas", "01TPLP004")
anggota = sb.text_input("Anggota kelompok", "- (dikerjakan mandiri)")

menu = sb.radio("Menu", ["Dashboard", "Kebutuhan Sistem", "Spesifikasi Hardware", "I/O dan Interconnection",
                         "Analisis Performa", "Bottleneck", "Alternatif Arsitektur", "Rekomendasi"])

sb.subheader("Kebutuhan sistem")
jenis = sb.selectbox("Jenis workload", list(WORKLOAD), index=1)
anggaran = sb.number_input("Anggaran (Rp)", min_value=5_000_000, max_value=50_000_000,
                           value=13_000_000, step=500_000)

sb.subheader("Konfigurasi awal")
pilih_cpu = sb.selectbox("CPU", list(CPU))
pilih_gpu = sb.selectbox("GPU", list(GPU))
pilih_ram = sb.selectbox("RAM (GB)", list(RAM))
pilih_storage = sb.selectbox("Storage", list(STORAGE), index=1)

sb.subheader("Simulasi penggunaan")
sb.selectbox("Skenario", ["Ringan", "Sedang", "Berat", "Manual"], index=1, key="skenario", on_change=isi_skenario)
beban = {n: sb.slider(f"{n} (%)", 0, 100, key=n) for n in ["CPU", "RAM", "Storage I/O", "GPU"]}

awal = buat_konfigurasi(pilih_cpu, pilih_gpu, pilih_ram, pilih_storage)
butuh = WORKLOAD[jenis]
cpu = CPU[pilih_cpu]
simpan = STORAGE[pilih_storage]

semua = {"Konfigurasi awal": awal}
for label, isi in ALTERNATIF.items():
    semua[label] = buat_konfigurasi(*isi)

# ================= HALAMAN =================
st.title("Computer Architecture Analyzer")
st.caption("Project Akhir Arsitektur dan Organisasi Komputer | Komputer Gaming")
st.info("Seluruh angka performa, skor, dan harga adalah data simulasi, bukan monitoring langsung.")

if menu == "Dashboard":
    st.subheader(f"{nama} | {nim}")
    st.write(f"Kelas {kelas} | Anggota: {anggota}")
    st.write(f"Workload: **{jenis}** | Anggaran: **{rupiah(anggaran)}**")
    tampil_metrik(beban)
    tampil_grafik(beban)
    for komponen, nilai in beban.items():
        tampil_status(komponen, nilai)

elif menu == "Kebutuhan Sistem":
    st.header("Identifikasi kebutuhan sistem")
    st.write(butuh["ket"])
    st.table([
        {"Parameter": "Jenis workload", "Kebutuhan": jenis, "Konfigurasi awal": "-", "Status": "-"},
        {"Parameter": "Core CPU minimum", "Kebutuhan": str(butuh["core"]), "Konfigurasi awal": str(cpu["core"]),
         "Status": "Terpenuhi" if cpu["core"] >= butuh["core"] else "Kurang"},
        {"Parameter": "RAM minimum", "Kebutuhan": f"{butuh['ram']} GB", "Konfigurasi awal": f"{pilih_ram} GB",
         "Status": "Terpenuhi" if pilih_ram >= butuh["ram"] else "Kurang"},
        {"Parameter": "GPU minimum (skor)", "Kebutuhan": str(butuh["gpu"]),
         "Konfigurasi awal": str(GPU[pilih_gpu]["skor"]),
         "Status": "Terpenuhi" if GPU[pilih_gpu]["skor"] >= butuh["gpu"] else "Kurang"},
        {"Parameter": "Storage minimum", "Kebutuhan": f"{butuh['storage']} GB",
         "Konfigurasi awal": f"{simpan['kapasitas']} GB",
         "Status": "Terpenuhi" if simpan["kapasitas"] >= butuh["storage"] else "Kurang"},
        {"Parameter": "Anggaran", "Kebutuhan": rupiah(anggaran), "Konfigurasi awal": rupiah(awal["biaya"]),
         "Status": "Terpenuhi" if awal["biaya"] <= anggaran else "Melebihi"},
    ])

elif menu == "Spesifikasi Hardware":
    st.header("Spesifikasi CPU")
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Core", cpu["core"])
    k2.metric("Thread", cpu["thread"])
    k3.metric("Clock", cpu["clock"])
    k4.metric("Arsitektur", "x86-64")
    st.write(f"{pilih_cpu}, {cpu['arsitektur']}")
    st.header("Memory dan cache")
    st.table([{"Komponen": "Cache L1", "Kapasitas": cpu["l1"], "Fungsi": "Paling cepat, paling dekat dengan core"},
              {"Komponen": "Cache L2", "Kapasitas": cpu["l2"], "Fungsi": "Penampung tingkat kedua"},
              {"Komponen": "Cache L3", "Kapasitas": cpu["l3"], "Fungsi": "Dipakai bersama antar-core"},
              {"Komponen": "RAM", "Kapasitas": f"{pilih_ram} GB {cpu['ram']}", "Fungsi": "Memori utama data aktif"}])
    st.header("Storage dan GPU")
    st.table([{"Item": "Jenis storage", "Nilai": simpan["jenis"]},
              {"Item": "Kapasitas", "Nilai": f"{simpan['kapasitas']} GB"},
              {"Item": "Kecepatan baca (simulasi)", "Nilai": f"{simpan['kecepatan']} MB/s"},
              {"Item": "GPU", "Nilai": pilih_gpu}])

elif menu == "I/O dan Interconnection":
    st.header("Hubungan antar komponen")
    jalur_storage = "CPU" if simpan["jenis"] == "SSD NVMe" else "Chipset"
    st.graphviz_chart(f"""
    digraph {{
        CPU -> RAM [label="Memory bus ({cpu['ram']})", dir=both];
        CPU -> GPU [label="{cpu['pcie']} x16", dir=both];
        CPU -> Chipset [label="DMI / Chipset link", dir=both];
        {jalur_storage} -> Storage [label="{simpan['bus']}", dir=both];
        Chipset -> USB [dir=both];
        Chipset -> Ethernet [dir=both];
    }}
    """)
    st.table([
        {"Interconnection": "Memory bus", "Fungsi": "Jalur data CPU dan RAM"},
        {"Interconnection": "PCIe", "Fungsi": "Jalur berkecepatan tinggi untuk GPU dan SSD NVMe"},
        {"Interconnection": "SATA III", "Fungsi": "Jalur HDD/SSD SATA, maksimal sekitar 600 MB/s"},
        {"Interconnection": "USB", "Fungsi": "Keyboard, mouse, headset, controller"},
        {"Interconnection": "Ethernet", "Fungsi": "Koneksi game online"},
    ])
    st.caption("Diagram konseptual. Topologi sebenarnya bergantung pada motherboard.")

elif menu == "Analisis Performa":
    st.header("Analisis performa")
    tampil_metrik(beban)
    tampil_grafik(beban)
    st.subheader("Pengujian tiga skenario")
    st.table([{"Skenario": s, **{n: f"{v}% ({status(v)})" for n, v in data.items()}}
              for s, data in SKENARIO.items()])
    st.line_chart({"Skenario": [1, 2, 3], **{n: [SKENARIO[s][n] for s in SKENARIO] for n in beban}},
                  x="Skenario")
    st.caption("1 = Ringan, 2 = Sedang, 3 = Berat")
    for s, data in SKENARIO.items():
        with st.expander(f"Penjelasan skenario {s}"):
            bermasalah = [n for n, v in data.items() if v >= 70]
            if not bermasalah:
                st.write("**Penyebab:** beban game ringan, semua komponen masih punya cadangan.")
                st.write("**Dampak:** sistem berjalan lancar.")
                st.write("**Rekomendasi:** belum perlu upgrade.")
            for n in bermasalah:
                st.markdown(f"**{n} {data[n]}% ({status(data[n])})**")
                st.write(f"Penyebab: {PENJELASAN[n]['penyebab']}")
                st.write(f"Dampak: {PENJELASAN[n]['dampak']}")
                st.write(f"Rekomendasi: {PENJELASAN[n]['saran']}")

elif menu == "Bottleneck":
    st.header("Deteksi potensi bottleneck")
    for komponen, nilai in beban.items():
        tampil_status(komponen, nilai)
        if nilai >= 70:
            st.write(f"**Penyebab:** {PENJELASAN[komponen]['penyebab']}")
            st.write(f"**Dampak:** {PENJELASAN[komponen]['dampak']}")
            st.write(f"**Rekomendasi:** {PENJELASAN[komponen]['saran']}")
    st.caption("0-69% Normal, 70-84% Warning, 85-100% Critical. Ambang simulasi, bukan bukti pasti "
               "bottleneck pada perangkat nyata.")

elif menu == "Alternatif Arsitektur":
    st.header("Perbandingan alternatif")
    st.table([{"Nama": label, "CPU": k["cpu"], "GPU": k["gpu"], "RAM": f"{k['ram']} GB", "Storage": k["storage"],
               "Biaya": rupiah(k["biaya"]), "Anggaran": "Sesuai" if k["biaya"] <= anggaran else "Melebihi",
               "Workload": "Memenuhi" if memenuhi(k, butuh) else "Kurang"} for label, k in semua.items()])
    st.subheader("Biaya (Rp)")
    st.bar_chart({"Konfigurasi": list(semua), "Biaya": [k["biaya"] for k in semua.values()]},
                 x="Konfigurasi", y="Biaya", color="#c44fc9")
    st.subheader("Proyeksi beban (%)")
    st.table([{"Konfigurasi": label, **{n: f"{v}%" for n, v in proyeksi(beban, awal, k).items()}}
              for label, k in semua.items()])
    st.caption("Rumus simulasi: beban awal x (kemampuan awal / kemampuan alternatif), maksimal 100%.")

else:
    st.header("Rekomendasi solusi")
    # Kandidat harus memenuhi kebutuhan workload DAN masuk anggaran
    kandidat = {label: k for label, k in semua.items() if memenuhi(k, butuh) and k["biaya"] <= anggaran}
    if kandidat:
        aman = {label: k for label, k in kandidat.items() if max(proyeksi(beban, awal, k).values()) < 70}
        if aman:
            terpilih = min(aman, key=lambda x: aman[x]["biaya"])
            alasan = "Konfigurasi termurah yang memenuhi workload dengan semua proyeksi beban Normal."
        else:
            terpilih = min(kandidat, key=lambda x: (max(proyeksi(beban, awal, kandidat[x]).values()),
                                                   kandidat[x]["biaya"]))
            alasan = "Konfigurasi dengan beban puncak paling rendah, tetapi masih ada komponen yang perlu dipantau."
        k = semua[terpilih]
        st.success(f"Konfigurasi terpilih: {terpilih}")
        st.write(f"**CPU:** {k['cpu']}")
        st.write(f"**GPU:** {k['gpu']}")
        st.write(f"**RAM:** {k['ram']} GB")
        st.write(f"**Storage:** {k['storage']}")
        st.write(f"**Total biaya:** {rupiah(k['biaya'])}")
        st.write(f"**Sisa anggaran:** {rupiah(anggaran - k['biaya'])}")
        st.write(f"**Alasan:** {alasan}")
        st.subheader("Proyeksi setelah memakai konfigurasi ini")
        hasil = proyeksi(beban, awal, k)
        tampil_metrik(hasil)
    else:
        cocok = [k for k in semua.values() if memenuhi(k, butuh)]
        if cocok:
            termurah = min(k["biaya"] for k in cocok)
            st.error(f"Anggaran belum cukup. Minimal {rupiah(termurah)} "
                     f"(kurang {rupiah(termurah - anggaran)}).")
        else:
            st.error("Belum ada konfigurasi yang memenuhi workload ini.")
    st.caption("Konfirmasi hasil dengan pengujian nyata (load test/benchmark) sebelum membeli.")

st.divider()
st.caption(f"Developed by {nama} | {nim} | {kelas} | Python & Streamlit")

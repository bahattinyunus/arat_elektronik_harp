import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Circle, Wedge, Polygon
from matplotlib.colors import LinearSegmentedColormap

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.edgecolor"] = "#1e3a5f"
plt.rcParams["axes.linewidth"] = 1.0

OUT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "assets", "team"))
os.makedirs(OUT_DIR, exist_ok=True)

BG_DARK = "#050a14"
PANEL_BG = "#0d1b2a"
BORDER_CYAN = "#00f2ff"
AMBER = "#ffae00"
CRIMSON = "#ff3b5c"
GREEN = "#38ef7d"
TEXT_MAIN = "#e6f1ff"
TEXT_MUTED = "#8899a6"


def _add_hud_header(fig, title, subtitle, accent=BORDER_CYAN):
    fig.text(
        0.03, 0.945, title,
        fontsize=18, fontweight="bold", color=TEXT_MAIN,
        ha="left", va="top"
    )
    fig.text(
        0.03, 0.902, subtitle,
        fontsize=10.5, color=accent,
        ha="left", va="top"
    )
    fig.text(
        0.97, 0.945, "ARAT OMEGA v3.0  |  TEKNOFEST 2026 EH",
        fontsize=10, fontweight="bold", color=TEXT_MUTED,
        ha="right", va="top"
    )


def generate_ed_squad():
    fig = plt.figure(figsize=(16, 9), dpi=150, facecolor=BG_DARK)
    _add_hud_header(
        fig,
        "ELEKTRONİK DESTEK (ED) EKİBİ — TEKNİK MİMARİ PANELİ",
        "Bahattin (AI / MUSIC DF / Bilişsel Karar)  &  Berin (TDOA / AOA Geolocation / GPS-PPS)",
        accent=BORDER_CYAN
    )

    # Panel 1: MUSIC Polar Azimuth Plot + 8-Element Vivaldi Array
    ax1 = fig.add_axes([0.04, 0.12, 0.28, 0.72], projection="polar", facecolor=PANEL_BG)
    theta = np.linspace(0, 2 * np.pi, 720)
    target_rad = np.deg2rad(90.0)
    music_spectrum = 0.08 + 0.92 * np.exp(-((np.angle(np.exp(1j * (theta - target_rad)))) ** 2) / (2 * np.deg2rad(4.5) ** 2))
    music_db = 20 * np.log10(music_spectrum / np.max(music_spectrum))
    ax1.plot(theta, music_db + 25, color=BORDER_CYAN, linewidth=2.2, label="MUSIC Pseudo-Spectrum")
    ax1.fill(theta, music_db + 25, color=BORDER_CYAN, alpha=0.18)

    # 8-element Vivaldi ring markers
    vivaldi_angles = np.linspace(0, 2 * np.pi, 8, endpoint=False)
    ax1.scatter(vivaldi_angles, np.full(8, 22), s=75, c=AMBER, marker="^", zorder=5, label="8x Vivaldi Dizisi")
    ax1.axvline(target_rad, color=GREEN, linestyle="--", linewidth=1.6)

    ax1.set_theta_zero_location("N")
    ax1.set_theta_direction(-1)
    ax1.set_ylim(0, 27)
    ax1.set_yticks([5, 15, 25])
    ax1.set_yticklabels(["-20 dB", "-10 dB", "0 dB"], color=TEXT_MUTED, fontsize=8)
    ax1.tick_params(axis="x", colors=TEXT_MAIN, labelsize=9)
    ax1.grid(color="#1f3b5c", linestyle=":", linewidth=0.9)
    ax1.set_title("MUSIC Yön Bulma (DF) — < 3° RMS\nHedef Yanca: 90.0°", color=TEXT_MAIN, fontsize=11.5, fontweight="bold", pad=16)
    ax1.legend(loc="lower center", bbox_to_anchor=(0.5, -0.15), ncol=1, facecolor=PANEL_BG, edgecolor="#1f3b5c", labelcolor=TEXT_MAIN, fontsize=8.5)

    # Panel 2: STFT Waterfall + CFAR Eşik Eğrisi
    ax2 = fig.add_axes([0.365, 0.44, 0.30, 0.40], facecolor=PANEL_BG)
    rng = np.random.default_rng(42)
    t_bins = np.linspace(0, 10, 120)
    f_bins = np.linspace(70, 600, 160)
    T, F = np.meshgrid(t_bins, f_bins)
    waterfall = rng.normal(-22, 2.5, size=T.shape)
    # Chirp / LPI radar trace
    chirp_f = 180 + 220 * ((T % 3.2) / 3.2)
    waterfall += 24 * np.exp(-((F - chirp_f) ** 2) / (2 * 9.0 ** 2))
    # Narrowband comms trace
    waterfall += 19 * np.exp(-((F - 470) ** 2) / (2 * 5.0 ** 2))

    cmap = LinearSegmentedColormap.from_list("arat_wf", ["#050a14", "#0a2e5c", "#00f2ff", "#ffae00"])
    ax2.imshow(waterfall, aspect="auto", origin="lower", extent=[0, 10, 70, 600], cmap=cmap)
    ax2.set_title("STFT Zaman-Frekans & LPI WVD Tespiti", color=TEXT_MAIN, fontsize=11, fontweight="bold", pad=8)
    ax2.set_xlabel("Zaman (ms)", color=TEXT_MUTED, fontsize=9)
    ax2.set_ylabel("Frekans (MHz)", color=TEXT_MUTED, fontsize=9)
    ax2.tick_params(colors=TEXT_MUTED, labelsize=8.5)

    # Panel 2b: PSD & Adaptive CA-CFAR Curve
    ax2b = fig.add_axes([0.365, 0.10, 0.30, 0.25], facecolor=PANEL_BG)
    freqs = np.linspace(70, 600, 300)
    noise_floor = -78 + rng.normal(0, 1.4, size=freqs.shape)
    psd = noise_floor + 32 * np.exp(-((freqs - 260) ** 2) / (2 * 7 ** 2)) + 26 * np.exp(-((freqs - 470) ** 2) / (2 * 5 ** 2))
    cfar_thresh = -72 + 2.0 * np.sin(freqs / 90.0)
    ax2b.plot(freqs, psd, color=BORDER_CYAN, lw=1.6, label="PSD (dBm)")
    ax2b.plot(freqs, cfar_thresh, color=CRIMSON, lw=1.4, linestyle="--", label="CA-CFAR Eşiği")
    ax2b.scatter([260, 470], [psd[np.argmin(np.abs(freqs - 260))], psd[np.argmin(np.abs(freqs - 470))]], color=GREEN, s=45, zorder=5, label="Tespit")
    ax2b.set_title("Spektrum & Adaptive CFAR Eşikleme", color=TEXT_MAIN, fontsize=10.5, fontweight="bold", pad=6)
    ax2b.set_xlabel("Frekans (MHz)", color=TEXT_MUTED, fontsize=9)
    ax2b.set_ylabel("Güç (dBm)", color=TEXT_MUTED, fontsize=9)
    ax2b.tick_params(colors=TEXT_MUTED, labelsize=8)
    ax2b.grid(color="#182b45", alpha=0.6)
    ax2b.legend(loc="upper right", facecolor=PANEL_BG, edgecolor="#1f3b5c", labelcolor=TEXT_MAIN, fontsize=7.5)

    # Panel 3: ED Squad KPI & Ownership Card
    ax3 = fig.add_axes([0.70, 0.10, 0.27, 0.74], facecolor=PANEL_BG)
    ax3.set_xlim(0, 1)
    ax3.set_ylim(0, 1)
    ax3.axis("off")
    card = FancyBboxPatch((0.02, 0.02), 0.96, 0.96, boxstyle="round,pad=0.02,rounding_size=0.03",
                          facecolor=PANEL_BG, edgecolor=BORDER_CYAN, linewidth=1.6)
    ax3.add_patch(card)

    ax3.text(0.5, 0.92, "ED ALT EKİP KPI & MODÜLLER", color=BORDER_CYAN, fontsize=11.5, fontweight="bold", ha="center")
    items = [
        ("BAHATTİN — Takım Kaptanı / AI & DF", AMBER, [
            "• Modüller: models.py, dl_classifier.py,",
            "  adss.py, autonomy_manager.py, lpi_detector.py",
            "• AI Hedef: >%98 AMC (1D-ResNet + Spec)",
            "• LPI Radar: >= 3/5 Çoğunluk Oylama (WVD)",
            "• DF Hedef: < 3° RMS (Dairesel Vivaldi)",
        ]),
        ("BERİN — TDOA/AOA & GNSS Uzmanı", GREEN, [
            "• Modüller: tracking.py (Geolocator,",
            "  KalmanFilterDOA, MultiTargetTrackerManager)",
            "• Konum: Çift İstasyon TDOA + AOA Füzyonu",
            "• Senkron: GPS/PPS Mikro-saniye Damga",
            "• İz Kapasitesi: 10 Eşzamanlı Hedef İzleme",
        ]),
        ("ORTAK SPEKTRUM & DONANIM", BORDER_CYAN, [
            "• Bant: 70 MHz - 6000 MHz (160 MHz BW)",
            "• SDR: Ettus USRP B210 / Pluto / Kraken",
            "• Çıktı: SigMF (cf32_le) & 2D Harita",
        ]),
    ]
    y_pos = 0.83
    for header, col, lines in items:
        ax3.text(0.08, y_pos, header, color=col, fontsize=9.8, fontweight="bold", ha="left")
        y_pos -= 0.045
        for ln in lines:
            ax3.text(0.08, y_pos, ln, color=TEXT_MAIN, fontsize=8.4, ha="left")
            y_pos -= 0.038
        y_pos -= 0.03

    out_path = os.path.join(OUT_DIR, "arat_ed_squad.png")
    fig.savefig(out_path, dpi=150, facecolor=BG_DARK)
    plt.close(fig)


def generate_et_squad():
    fig = plt.figure(figsize=(16, 9), dpi=150, facecolor=BG_DARK)
    _add_hud_header(
        fig,
        "ELEKTRONİK TAARRUZ (ET) EKİBİ — TEKNİK MİMARİ PANELİ",
        "Egehan (Sürekli/Arabakışlı Karıştırma & RF PA/SWaP)  &  İrem (Telsiz Dinleme, Voice & GNSS Spoofing)",
        accent=AMBER
    )

    # Panel 1: Spot vs Sweep vs Barrage Spectral Power Profiles
    ax1 = fig.add_axes([0.05, 0.50, 0.42, 0.34], facecolor=PANEL_BG)
    f = np.linspace(100, 200, 500)
    spot = -50 + 42 * np.exp(-((f - 150) ** 2) / (2 * 1.5 ** 2))
    sweep = -50 + 30 * (np.exp(-((f - 125) ** 2) / (2 * 2.5 ** 2)) + np.exp(-((f - 145) ** 2) / (2 * 2.5 ** 2)) + np.exp(-((f - 165) ** 2) / (2 * 2.5 ** 2)))
    barrage = -50 + 21 * ((f >= 115) & (f <= 185)).astype(float)
    ax1.plot(f, spot, color=CRIMSON, lw=2.0, label="Spot Karıştırma (NoiseJammer)")
    ax1.plot(f, sweep, color=AMBER, lw=1.8, linestyle="--", label="Sweep / FHSS (FrequencyHoppingJammer)")
    ax1.fill_between(f, -52, barrage, color=BORDER_CYAN, alpha=0.22, label="Baraj Karıştırma (BarrageJammer)")
    ax1.set_title("Sürekli Karıştırma Spektral Güç Profilleri", color=TEXT_MAIN, fontsize=11, fontweight="bold", pad=8)
    ax1.set_xlabel("Frekans (MHz)", color=TEXT_MUTED, fontsize=9)
    ax1.set_ylabel("Çıkış Gücü (dBm)", color=TEXT_MUTED, fontsize=9)
    ax1.tick_params(colors=TEXT_MUTED, labelsize=8.5)
    ax1.grid(color="#182b45", alpha=0.6)
    ax1.legend(loc="upper right", facecolor=PANEL_BG, edgecolor="#1f3b5c", labelcolor=TEXT_MAIN, fontsize=8)

    # Panel 2: Look-Through (%90 TX / %10 RX) Interleaved Waveform
    ax2 = fig.add_axes([0.05, 0.10, 0.42, 0.30], facecolor=PANEL_BG)
    rng = np.random.default_rng(7)
    t = np.linspace(0, 20, 1000)
    tx_mask = (t % 10.0) < 9.0
    sig = np.where(tx_mask, rng.normal(0, 0.85, size=t.shape), 0.0)
    ax2.plot(t, sig, color=AMBER, lw=0.9)
    ax2.axvspan(0, 9, color=AMBER, alpha=0.10, label="%90 TX Karıştırma Fazı")
    ax2.axvspan(9, 10, color=GREEN, alpha=0.22, label="%10 RX Arabakışlı Dinleme")
    ax2.axvspan(10, 19, color=AMBER, alpha=0.10)
    ax2.axvspan(19, 20, color=GREEN, alpha=0.22)
    ax2.set_title("Arabakışlı (Look-Through) Zaman Paylaşımı — JammerCoordinator", color=TEXT_MAIN, fontsize=11, fontweight="bold", pad=8)
    ax2.set_xlabel("Zaman Penceresi (ms)", color=TEXT_MUTED, fontsize=9)
    ax2.set_ylabel("Normalize Genlik", color=TEXT_MUTED, fontsize=9)
    ax2.set_ylim(-3.2, 3.2)
    ax2.tick_params(colors=TEXT_MUTED, labelsize=8.5)
    ax2.grid(color="#182b45", alpha=0.6)
    ax2.legend(loc="upper right", facecolor=PANEL_BG, edgecolor="#1f3b5c", labelcolor=TEXT_MAIN, fontsize=8)

    # Panel 3: SWaP-C 150W Power Budget Bar Chart
    ax3 = fig.add_axes([0.53, 0.52, 0.43, 0.32], facecolor=PANEL_BG)
    cats = ["4x GaN PA\n(ET Çıkış)", "SBC + USRP\n(ED/İşlem)", "Aktif Fan &\nRegülatör", "TOPLAM\n(Tahmini)", "Şartname\nLimiti"]
    vals = [85, 25, 18, 128, 150]
    cols = [AMBER, BORDER_CYAN, "#7b61ff", GREEN, CRIMSON]
    bars = ax3.barh(cats[::-1], vals[::-1], color=cols[::-1], height=0.56, alpha=0.9)
    ax3.axvline(150, color=CRIMSON, linestyle="--", lw=1.6)
    for bar, v in zip(bars, vals[::-1]):
        ax3.text(v + 2.5, bar.get_y() + bar.get_height() / 2, f"{v} W", color=TEXT_MAIN, va="center", fontsize=9.5, fontweight="bold")
    ax3.set_xlim(0, 178)
    ax3.set_title("SWaP-C Güç Bütçesi (< 150 W Laptop Hariç)", color=TEXT_MAIN, fontsize=11, fontweight="bold", pad=8)
    ax3.set_xlabel("Güç Tüketimi (Watt)", color=TEXT_MUTED, fontsize=9)
    ax3.tick_params(colors=TEXT_MAIN, labelsize=8.8)
    ax3.grid(axis="x", color="#182b45", alpha=0.6)

    # Panel 4: Egehan & Irem ET Pipeline Card
    ax4 = fig.add_axes([0.53, 0.08, 0.43, 0.36], facecolor=PANEL_BG)
    ax4.set_xlim(-0.04, 1.04)
    ax4.set_ylim(-0.05, 1.05)
    ax4.axis("off")
    card = FancyBboxPatch((0.0, 0.0), 1.0, 1.0, boxstyle="round,pad=0.02,rounding_size=0.03",
                          facecolor=PANEL_BG, edgecolor=AMBER, linewidth=1.6)
    ax4.add_patch(card)

    ax4.text(0.05, 0.86, "EGEHAN — RF Güç, Karıştırma & Termal/SWaP", color=AMBER, fontsize=10.2, fontweight="bold")
    ax4.text(0.05, 0.76, "• Sınıflar: NoiseJammer, BarrageJammer, AdaptiveNoiseJammer, JammerCoordinator", color=TEXT_MAIN, fontsize=8.5)
    ax4.text(0.05, 0.67, "• SWaP: < 20 kg (17.6 kg)  |  ≤ 220 cm (120 cm Tripod + 100 cm Log-Periyodik)", color=TEXT_MAIN, fontsize=8.5)
    ax4.text(0.05, 0.58, "• Soğutma: Metal Kafes + Çift Fanlı Aktif Hava Tüneli + Görev Döngüsü Koruması", color=TEXT_MAIN, fontsize=8.5)

    ax4.text(0.05, 0.41, "İREM — Sinyal Dinleme, Telsiz & GNSS Aldatma", color=GREEN, fontsize=10.2, fontweight="bold")
    ax4.text(0.05, 0.31, "• Sınıflar: AnalogDemodulator, ParameterExtractor, AnalogVoiceJammer, DRFMKernel", color=TEXT_MAIN, fontsize=8.5)
    ax4.text(0.05, 0.22, "• Telsiz Aldatma: FM Capture Effect (+3..+6 dB) ile Sentetik Ses Enjeksiyonu", color=TEXT_MAIN, fontsize=8.5)
    ax4.text(0.05, 0.13, "• GNSS & DRFM: 4 Sahte Uydulu GPS L1/L2 Spoofing & RGPO/VGPO Sahte Hedef", color=TEXT_MAIN, fontsize=8.5)

    out_path = os.path.join(OUT_DIR, "arat_et_squad.png")
    fig.savefig(out_path, dpi=150, facecolor=BG_DARK)
    plt.close(fig)


def generate_6week_roadmap():
    fig = plt.figure(figsize=(16, 9), dpi=150, facecolor=BG_DARK)
    _add_hud_header(
        fig,
        "6 HAFTALIK SPRİNT & TEKNOFEST 2026 YOL HARİTASI",
        "Sıfırdan KTR Teslimine Adım Adım Mühendislik Akışı ve Üyeler Arası Teslimat Zinciri",
        accent=BORDER_CYAN
    )

    ax = fig.add_axes([0.03, 0.07, 0.94, 0.79], facecolor=PANEL_BG)
    ax.set_xlim(-0.62, 6.32)
    ax.set_ylim(-0.35, 4.65)
    ax.axis("off")

    # Background week columns
    week_titles = [
        ("W1: Temeller", "SDR, DF, RF, GPS"),
        ("W2: Araçlar", "GNU Radio & Sim"),
        ("W3: Mimari", "Anten & 150W SWaP"),
        ("W4: Python/AI", "CNN, TDOA, WAV, IQ"),
        ("W5: Entegrasyon", "OODA, GUI & %90/10"),
        ("W6: KTR Raporu", "Bölüm 1–6 Teslim"),
    ]
    for w_idx, (wt, ws) in enumerate(week_titles):
        x0 = 0.25 + w_idx * 1.0
        col_box = FancyBboxPatch((x0, 0.15), 0.90, 4.25, boxstyle="round,pad=0.02,rounding_size=0.05",
                                 facecolor="#091526", edgecolor="#1b3454", linewidth=1.1)
        ax.add_patch(col_box)
        ax.text(x0 + 0.45, 4.22, wt, color=BORDER_CYAN if w_idx < 3 else AMBER, fontsize=10.5, fontweight="bold", ha="center")
        ax.text(x0 + 0.45, 3.98, ws, color=TEXT_MUTED, fontsize=8.3, ha="center")

    members = [
        ("BAHATTİN\n(ED / Kaptan)", BORDER_CYAN, 3.35, [
            "SDR & IQ\nModülasyonlar",
            "GNU Radio &\nGQRX Akışı",
            "8-Vivaldi &\nMUSIC < 3°",
            "CNN Sınıflama\nSNR Testi",
            "ED Zinciri\nKonsol Demosu",
            "KTR Böl. 1 & 4\n(ED & Mimari)"
        ]),
        ("BERİN\n(ED / Konum)", GREEN, 2.40, [
            "DF, TDOA &\nAOA Teorisi",
            "Python TDOA\nGecikme Sim.",
            "Veri Bağı &\nSWaP Bütçesi",
            "Python 2D\nHarita Kodu",
            "Taktik Harita\nGUI Demosu",
            "KTR Böl. 2 &\nKonum Analizi"
        ]),
        ("EGEHAN\n(ET / RF-PA)", AMBER, 1.45, [
            "RF dB/dBm &\nJamming Tür.",
            "GNU Radio\nSweep/Baraj",
            "4-Bant PA &\n150W Termal",
            "Python DSP\nSigMF IQ Üret.",
            "Arabakışlı\n%90TX/%10RX",
            "KTR Böl. 3 & 5\n(SWaP & ET)"
        ]),
        ("İREM\n(ET / Aldatma)", "#c77dff", 0.50, [
            "NBFM Telsiz &\nGPS L1 Yapısı",
            "Demodülasyon\n& gps-sdr-sim",
            "Capture Effect\nSes Akış Planı",
            "Python NBFM\nIQ -> WAV",
            "GPS + Telsiz\nSpoofing Test",
            "KTR Böl. 5 & 6\n(Aldatma/Test)"
        ]),
    ]

    for name, color, y, tasks in members:
        ax.text(-0.20, y + 0.22, name, color=color, fontsize=9.2, fontweight="bold", ha="center", va="center")
        for w_idx, task_txt in enumerate(tasks):
            x0 = 0.30 + w_idx * 1.0
            card = FancyBboxPatch((x0, y - 0.05), 0.80, 0.56, boxstyle="round,pad=0.015,rounding_size=0.04",
                                  facecolor="#0e223d", edgecolor=color, linewidth=1.3)
            ax.add_patch(card)
            ax.text(x0 + 0.40, y + 0.23, task_txt, color=TEXT_MAIN, fontsize=8.0, ha="center", va="center")
            if w_idx < 5:
                ax.annotate("", xy=(x0 + 0.99, y + 0.23), xytext=(x0 + 0.82, y + 0.23),
                            arrowprops=dict(arrowstyle="->", color=color, lw=1.2, alpha=0.8))

    # TEKNOFEST Milestones along bottom
    milestones = [
        (0.35, "10 Mart: Son Başvuru", BORDER_CYAN),
        (1.65, "24 Mart: TYF (Teknik Yeterlilik)", GREEN),
        (3.45, "30 Nisan: KTR (%15)  |  14 Temmuz: STV (%15)  |  Ağu-Eyl: Final (%70)", AMBER),
    ]
    for mx, mtxt, mcol in milestones:
        ax.scatter([mx], [-0.14], s=80, color=mcol, zorder=6)
        ax.text(mx + 0.08, -0.14, mtxt, color=mcol, fontsize=8.5, fontweight="bold", va="center")

    out_path = os.path.join(OUT_DIR, "arat_6week_roadmap.png")
    fig.savefig(out_path, dpi=150, facecolor=BG_DARK)
    plt.close(fig)


def generate_field_ops():
    fig = plt.figure(figsize=(16, 9), dpi=150, facecolor=BG_DARK)
    _add_hud_header(
        fig,
        "1x1 KM² SAHA OPERASYONU & ÇİFT İSTASYON TDOA/AOA HARİTASI",
        "Ana İstasyon (360° DF + ET)  &  Yavru İstasyon (90° Vivaldi + ET)  —  GPS/PPS Senkronizasyonu",
        accent=GREEN
    )

    ax = fig.add_axes([0.05, 0.10, 0.56, 0.72], facecolor="#071322")
    ax.set_xlim(0, 1000)
    ax.set_ylim(0, 1000)
    ax.set_xlabel("Doğu-Batı Mesafesi (Metre)", color=TEXT_MUTED, fontsize=9.5)
    ax.set_ylabel("Kuzey-Güney Mesafesi (Metre)", color=TEXT_MUTED, fontsize=9.5)
    ax.tick_params(colors=TEXT_MUTED, labelsize=8.5)
    ax.grid(color="#153252", linestyle="--", linewidth=0.7)

    ana = np.array([220.0, 220.0])
    yavru = np.array([790.0, 250.0])
    target = np.array([530.0, 760.0])

    # Mathematical TDOA hyperbola contour: |d1 - d2| = const
    gx = np.linspace(0, 1000, 300)
    gy = np.linspace(0, 1000, 300)
    GX, GY = np.meshgrid(gx, gy)
    d1 = np.sqrt((GX - ana[0]) ** 2 + (GY - ana[1]) ** 2)
    d2 = np.sqrt((GX - yavru[0]) ** 2 + (GY - yavru[1]) ** 2)
    true_diff = np.linalg.norm(target - ana) - np.linalg.norm(target - yavru)
    ax.contour(GX, GY, d1 - d2, levels=[true_diff], colors=[BORDER_CYAN], linewidths=2.0, linestyles="-")
    ax.text(350, 560, "TDOA Hiperbol Eğrisi", color=BORDER_CYAN, fontsize=9, fontweight="bold", rotation=32)

    # AOA bearing lines
    ax.plot([ana[0], target[0]], [ana[1], target[1]], color=GREEN, linestyle="-.", lw=1.6, label="Ana Ünite AOA (<3° RMS)")
    ax.plot([yavru[0], target[0]], [yavru[1], target[1]], color=GREEN, linestyle=":", lw=1.8, label="Yavru Ünite AOA (90° Vivaldi)")

    # Jamming cone from Ana Station toward Target
    ang_deg = np.degrees(np.arctan2(target[1] - ana[1], target[0] - ana[0]))
    cone = Wedge(ana, 700, ang_deg - 10, ang_deg + 10, facecolor=AMBER, alpha=0.14, edgecolor=AMBER, linestyle="--", lw=1.2, label="Log-Periyodik ET Karıştırma Konisi")
    ax.add_patch(cone)

    # Tactical Data Link + GPS Sync
    ax.plot([ana[0], yavru[0]], [ana[1], yavru[1]], color="#7b61ff", linestyle="--", lw=2.0, label="WiFi Veri Bağı + GPS/PPS Senkron")
    ax.scatter([ana[0], yavru[0]], [ana[1], yavru[1]], s=170, c=BORDER_CYAN, marker="s", zorder=6)
    ax.scatter([target[0]], [target[1]], s=220, c=CRIMSON, marker="*", zorder=7, label="Hedef İHA / Telsiz")

    ax.text(ana[0], ana[1] - 32, "ANA İSTASYON\n(8x Vivaldi + ET)\n7.8 kg | ≤220 cm", color=TEXT_MAIN, fontsize=8.5, fontweight="bold", ha="center", va="top")
    ax.text(yavru[0], yavru[1] - 32, "YAVRU İSTASYON\n(90° Vivaldi + ET)\n5.6 kg | ≤220 cm", color=TEXT_MAIN, fontsize=8.5, fontweight="bold", ha="center", va="top")
    ax.text(target[0] + 25, target[1] + 25, "HEDEF İHA / TELSİZ\n(TDOA + AOA Kestirim)", color=CRIMSON, fontsize=9, fontweight="bold")

    ax.set_title("1000m × 1000m Açık Saha Konuşlanma & Füzyon Geometrisi", color=TEXT_MAIN, fontsize=11, fontweight="bold", pad=10)
    ax.legend(loc="upper left", facecolor=PANEL_BG, edgecolor="#1f3b5c", labelcolor=TEXT_MAIN, fontsize=8)

    # Right Side: Final Day Ops Checklist Card
    ax2 = fig.add_axes([0.64, 0.10, 0.33, 0.75], facecolor=PANEL_BG)
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 1)
    ax2.axis("off")
    card = FancyBboxPatch((0.02, 0.02), 0.96, 0.96, boxstyle="round,pad=0.02,rounding_size=0.03",
                          facecolor=PANEL_BG, edgecolor=GREEN, linewidth=1.6)
    ax2.add_patch(card)

    ax2.text(0.5, 0.93, "FİNAL GÜNÜ SAHA ROLLERİ (MAKS 5 KİŞİ)", color=GREEN, fontsize=10.8, fontweight="bold", ha="center")
    roles = [
        ("1. Bahattin — Canlı Konsol & Otonomi", BORDER_CYAN, [
            "• Arat Taktik UI (GUI/CLI) ve AI tespiti",
            "• MUSIC DF ve Otonom ET tetikleme",
        ]),
        ("2. Berin — Yavru İstasyon & TDOA/GPS", GREEN, [
            "• Yavru ünite kurulumu ve GPS/PPS kilidi",
            "• 2D Geolocation & GNSS L1/L2 spoofing",
        ]),
        ("3. Egehan — RF Teknik Kontrol & PA", AMBER, [
            "• <220 cm, <20 kg, <150 W teknik kontrol",
            "• GaN PA termal izleme ve batarya güvenliği",
        ]),
        ("4. İrem — Dinleme & Ses Aldatma", "#c77dff", [
            "• Analog telsiz demodülasyon / WAV kayıt",
            "• Capture Effect ses enjeksiyonu yönetimi",
        ]),
        ("5. Saha Kısıtları & B Planı", CRIMSON, [
            "• TDOA saparsa: Ana Ünite MUSIC AOA",
            "• Co-site riskinde: %90 TX / %10 RX kesim",
        ]),
    ]
    y = 0.85
    for r_head, r_col, r_lines in roles:
        ax2.text(0.06, y, r_head, color=r_col, fontsize=9.5, fontweight="bold")
        y -= 0.042
        for rl in r_lines:
            ax2.text(0.06, y, rl, color=TEXT_MAIN, fontsize=8.4)
            y -= 0.038
        y -= 0.032

    out_path = os.path.join(OUT_DIR, "arat_field_ops.png")
    fig.savefig(out_path, dpi=150, facecolor=BG_DARK)
    plt.close(fig)


if __name__ == "__main__":
    generate_ed_squad()
    generate_et_squad()
    generate_6week_roadmap()
    generate_field_ops()
    print("Generated 4 tactical engineering visuals in:", OUT_DIR)

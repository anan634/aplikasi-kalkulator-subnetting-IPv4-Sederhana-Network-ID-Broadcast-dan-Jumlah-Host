import ipaddress
import io
import csv
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="IPv4 Subnet Calculator",
    page_icon="🌐",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] {font-family: Inter, sans-serif;}
.stApp {background:#f4f7fb;color:#17243a;}
.block-container {max-width:1200px;padding-top:2rem;padding-bottom:3rem;}
[data-testid="stSidebar"] {background:#ffffff;border-right:1px solid #e5ebf3;}
.hero {
  background:linear-gradient(115deg,#123b70,#1769aa);
  padding:30px 32px;border-radius:18px;color:white;margin-bottom:22px;
}
.hero h1 {font-size:2rem;font-weight:800;margin:0 0 8px;color:white;}
.hero p {color:#d9eaff;margin:0;font-size:1rem;}
.eyebrow {font-size:.72rem;letter-spacing:.15em;font-weight:800;color:#a9d5ff;}
.metric {
  background:white;border:1px solid #e3eaf3;border-radius:15px;
  padding:18px 18px;min-height:112px;box-shadow:0 4px 15px rgba(25,55,90,.04);
}
.metric-label {font-size:.8rem;color:#718096;margin-bottom:9px;}
.metric-value {font-size:1.22rem;font-weight:800;color:#163d68;overflow-wrap:anywhere;}
.metric-note {font-size:.73rem;color:#1685a5;margin-top:6px;}
.section {font-size:1.12rem;font-weight:800;color:#193b62;margin:12px 0;}
.panel {
  background:white;border:1px solid #e3eaf3;border-radius:15px;
  padding:18px 20px;margin:10px 0;
}
.stButton>button,.stDownloadButton>button {
  border-radius:9px;font-weight:700;min-height:42px;
}
div[data-testid="stMetric"] {
  background:white;border:1px solid #e3eaf3;padding:13px 15px;border-radius:12px;
}
div[data-testid="stMetricLabel"] {color:#718096;}
div[data-testid="stMetricValue"] {color:#163d68;}
</style>
""", unsafe_allow_html=True)

def make_card(label, value, note):
    st.markdown(
        f'<div class="metric"><div class="metric-label">{label}</div>'
        f'<div class="metric-value">{value}</div>'
        f'<div class="metric-note">{note}</div></div>',
        unsafe_allow_html=True
    )

def host_information(net):
    count = net.num_addresses
    if net.prefixlen <= 30:
        return str(net.network_address + 1), str(net.broadcast_address - 1), count - 2
    if net.prefixlen == 31:
        return str(net.network_address), str(net.broadcast_address), 2
    return str(net.network_address), str(net.network_address), 1

def csv_bytes(rows):
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue().encode("utf-8-sig")

with st.sidebar:
    st.markdown("## 🌐 IPv4 Toolkit")
    st.caption("NETWORKING MADE SIMPLE")
    st.divider()
    page = st.radio(
        "Menu",
        ["Subnet Calculator", "Subnet Planner", "Tentang Aplikasi"],
        label_visibility="collapsed"
    )
    st.divider()
    st.caption("Tugas PTI 12")
    st.caption("Nomor urut: 14")
    st.caption("Dibuat menggunakan Python & Streamlit")

st.markdown("""
<div class="hero">
  <div class="eyebrow">NETWORKING • IPV4</div>
  <h1>IPv4 Subnet Calculator</h1>
  <p>Hitung informasi jaringan IPv4 dengan cepat, mudah, dan akurat.</p>
</div>
""", unsafe_allow_html=True)

if page == "Subnet Calculator":
    st.markdown('<div class="section">1. Masukkan informasi jaringan</div>', unsafe_allow_html=True)
    with st.container(border=True):
        col1, col2 = st.columns([2, 1])
        with col1:
            ip_text = st.text_input("IP Address", value="192.168.1.10", help="Contoh: 192.168.1.10")
        with col2:
            prefix = st.selectbox("Prefix CIDR", list(range(1, 33)), index=23,
                                  format_func=lambda x: f"/{x}")
        submitted = st.button("Hitung Subnet", type="primary", use_container_width=True)

    try:
        interface = ipaddress.IPv4Interface(f"{ip_text.strip()}/{prefix}")
        network = interface.network
    except ValueError:
        st.error("IP Address tidak valid. Masukkan IPv4 dengan format, misalnya 192.168.1.10.")
        st.stop()

    first_host, last_host, usable = host_information(network)
    total = network.num_addresses

    st.markdown('<div class="section">2. Hasil perhitungan</div>', unsafe_allow_html=True)
    st.caption(f"Hasil untuk alamat **{interface.ip}/{prefix}**")

    r1 = st.columns(4)
    with r1[0]:
        make_card("NETWORK ID", str(network.network_address), "Identitas jaringan")
    with r1[1]:
        make_card("BROADCAST ADDRESS", str(network.broadcast_address), "Alamat broadcast")
    with r1[2]:
        make_card("SUBNET MASK", str(network.netmask), f"Prefix /{prefix}")
    with r1[3]:
        make_card("JUMLAH HOST", f"{usable:,}".replace(",", "."), "Alamat host yang tersedia")

    st.markdown('<div class="section">3. Rentang dan kapasitas IP</div>', unsafe_allow_html=True)
    a, b, c = st.columns(3)
    with a:
        st.metric("IP host pertama", first_host)
    with b:
        st.metric("IP host terakhir", last_host)
    with c:
        st.metric("Total alamat IP", f"{total:,}".replace(",", "."))

    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown("**Penjelasan singkat hasil**")
    st.write(f"- **Network ID** adalah alamat yang mengidentifikasi jaringan: `{network.network_address}`.")
    st.write(f"- **Broadcast Address** adalah alamat untuk mengirim data ke seluruh perangkat dalam subnet: `{network.broadcast_address}`.")
    st.write(f"- **Subnet Mask** menunjukkan bagian network dan host: `{network.netmask}`.")
    st.write(f"- **Jumlah host** adalah jumlah alamat yang umumnya dapat dipakai perangkat: `{usable}`.")
    if prefix == 31:
        st.info("Prefix /31 biasa digunakan untuk koneksi point-to-point; kedua alamat dapat digunakan.")
    elif prefix == 32:
        st.info("Prefix /32 mewakili satu alamat IP saja.")
    st.markdown('</div>', unsafe_allow_html=True)

    export_rows = [{
        "IP Address": str(interface.ip),
        "Prefix": f"/{prefix}",
        "Network ID": str(network.network_address),
        "Broadcast Address": str(network.broadcast_address),
        "Subnet Mask": str(network.netmask),
        "IP Host Pertama": first_host,
        "IP Host Terakhir": last_host,
        "Total IP": total,
        "Jumlah Host": usable
    }]
    st.download_button(
        "⬇️ Download hasil (CSV)",
        data=csv_bytes(export_rows),
        file_name="hasil_subnetting_ipv4.csv",
        mime="text/csv"
    )

elif page == "Subnet Planner":
    st.markdown('<div class="section">Subnet Planner</div>', unsafe_allow_html=True)
    st.write("Fitur ini membagi satu jaringan utama menjadi beberapa subnet yang lebih kecil.")
    with st.container(border=True):
        col1, col2 = st.columns(2)
        with col1:
            base_ip = st.text_input("IP Address jaringan", "192.168.1.10")
        with col2:
            base_prefix = st.selectbox("Prefix jaringan utama", list(range(1, 33)), index=23,
                                       format_func=lambda x: f"/{x}")
    try:
        base_network = ipaddress.IPv4Interface(f"{base_ip.strip()}/{base_prefix}").network
    except ValueError:
        st.error("IP Address atau prefix tidak valid.")
        st.stop()

    st.info(f"Jaringan utama yang dianalisis: **{base_network}**")
    if base_prefix == 32:
        st.warning("Jaringan /32 tidak dapat dibagi lagi menjadi subnet yang lebih kecil.")
    else:
        child_prefix = st.selectbox(
            "Pilih prefix subnet baru",
            list(range(base_prefix + 1, 33)),
            format_func=lambda x: f"/{x}"
        )
        subnets = list(base_network.subnets(new_prefix=child_prefix))
        st.metric("Jumlah subnet", len(subnets))
        st.metric("Total alamat per subnet", subnets[0].num_addresses)

        rows = []
        for number, subnet in enumerate(subnets, start=1):
            first, last, hosts = host_information(subnet)
            rows.append({
                "No": number,
                "Network ID": str(subnet.network_address),
                "Host Pertama": first,
                "Host Terakhir": last,
                "Broadcast": str(subnet.broadcast_address),
                "Jumlah Host": hosts
            })
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
        st.download_button(
            "⬇️ Download daftar subnet (CSV)",
            data=csv_bytes(rows),
            file_name="daftar_subnet.csv",
            mime="text/csv"
        )

elif page == "Tentang Aplikasi":
    st.markdown('<div class="section">Tentang IPv4 Subnet Calculator</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="panel">
      <h3 style="color:#163d68">Apa fungsi aplikasi ini?</h3>
      Aplikasi ini membantu pengguna menghitung pembagian jaringan IPv4 berdasarkan alamat IP
      dan prefix CIDR yang dimasukkan.
      <br><br>
      <b>Fitur utama:</b>
      <ul>
        <li>Menghitung Network ID.</li>
        <li>Menentukan Broadcast Address.</li>
        <li>Menampilkan Subnet Mask.</li>
        <li>Menghitung total alamat IP dan jumlah host.</li>
        <li>Menampilkan rentang IP host.</li>
        <li>Membagi jaringan menjadi subnet melalui Subnet Planner.</li>
        <li>Mengunduh hasil perhitungan dalam format CSV.</li>
      </ul>
      <b>Teknologi:</b> Python, Streamlit, ipaddress, dan Pandas.
    </div>
    """, unsafe_allow_html=True)

st.divider()
st.markdown(
    "<div style='text-align:center;color:#8190a5;font-size:.8rem'>"
    "IPv4 Subnet Calculator • Tugas PTI 12 • Nomor Urut 14"
    "</div>",
    unsafe_allow_html=True
)

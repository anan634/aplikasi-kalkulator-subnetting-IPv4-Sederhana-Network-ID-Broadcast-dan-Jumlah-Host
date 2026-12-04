import ipaddress
import streamlit as st

st.set_page_config(
    page_title="Kalkulator Subnetting IPv4",
    page_icon="🌐",
    layout="centered"
)

st.title("🌐 Kalkulator Subnetting IPv4")
st.write(
    "Aplikasi sederhana untuk menghitung Network ID, Broadcast Address, "
    "Subnet Mask, dan jumlah host berdasarkan alamat IPv4."
)

st.divider()

with st.form("subnet_form"):
    ip_input = st.text_input(
        "IP Address",
        placeholder="Contoh: 192.168.1.10"
    )
    prefix_input = st.selectbox(
        "Prefix CIDR",
        options=list(range(8, 31)),
        index=16,
        format_func=lambda value: f"/{value}"
    )
    submitted = st.form_submit_button(
        "Hitung Subnetting",
        use_container_width=True
    )

if submitted:
    try:
        # strict=False menerima alamat host dan mengubahnya ke network address.
        interface = ipaddress.IPv4Interface(f"{ip_input.strip()}/{prefix_input}")
        network = interface.network

        total_ip = network.num_addresses
        usable_host = max(total_ip - 2, 0)

        st.success("Perhitungan subnetting berhasil!")

        st.subheader("Hasil Perhitungan")

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Network ID", str(network.network_address))
            st.metric("Subnet Mask", str(network.netmask))
            st.metric("Total IP Address", f"{total_ip:,}".replace(",", "."))
        with col2:
            st.metric("Broadcast Address", str(network.broadcast_address))
            st.metric("Prefix CIDR", f"/{prefix_input}")
            st.metric("Usable Host", f"{usable_host:,}".replace(",", "."))

        st.subheader("Rentang IP Host")

        if network.num_addresses > 2:
            first_host = network.network_address + 1
            last_host = network.broadcast_address - 1
            st.write(f"**IP Host Pertama:** `{first_host}`")
            st.write(f"**IP Host Terakhir:** `{last_host}`")
        elif network.num_addresses == 2:
            st.info(
                "Subnet ini hanya memiliki 2 alamat IP. "
                "Pada subnet /31, kedua alamat dapat digunakan pada link point-to-point."
            )
            st.write("**Rentang alamat:**")
            st.write(f"`{network.network_address}` sampai `{network.broadcast_address}`")
        else:
            st.info(
                "Subnet /32 hanya berisi satu alamat IP dan tidak memiliki "
                "rentang host terpisah."
            )

        st.subheader("Informasi Tambahan")
        st.write(f"**IP yang dimasukkan:** `{interface.ip}`")
        st.write(f"**Alamat jaringan:** `{network}`")
        st.write(f"**Wildcard Mask:** `{network.hostmask}`")
        st.write(f"**Jenis alamat:** {'Private' if network.is_private else 'Public atau khusus'}")

        with st.expander("Apa arti hasil perhitungan?"):
            st.markdown("""
            - **Network ID:** alamat yang menjadi identitas jaringan.
            - **Broadcast Address:** alamat untuk mengirim data ke seluruh host dalam subnet.
            - **Subnet Mask:** penanda bagian network dan host pada alamat IPv4.
            - **Total IP:** jumlah seluruh alamat IP dalam subnet.
            - **Usable Host:** jumlah alamat yang umumnya dapat diberikan kepada perangkat.
            - **First Host dan Last Host:** alamat host pertama dan terakhir yang tersedia.
            """)

    except ValueError:
        st.error(
            "Input tidak valid. Periksa kembali alamat IPv4 dan prefix CIDR yang dipilih. "
            "Contoh IP yang benar: 192.168.1.10"
        )

st.divider()
st.caption("Tugas PTI 12 | Kalkulator Subnetting IPv4 | Python & Streamlit")

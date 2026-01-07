import streamlit as st

#ini adalah halaman utama
st.title('aplikasi perhhitungan luas bangun datar')
st.header('ini buatan anak SI')

menu = st.sidebar.selectbox('Pilih Menu', ['Luas Persegi', 'Luas segitiga', 'Luas Lingkaran'])

if menu == 'Luas Persegi':
    st.write('Menghitung Luas Persegi')
    st.image('data:image/png;base64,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', caption='rumus luas persegi', width=500)
    def luas_persegi(a):
        return a * a
    sisi = st.number_input('Masukkan panjang sisi persegi', min_value=0, )
    if st.button('Hitung Luas Persegi'):
        luas = luas_persegi(sisi)
        st.success(f'Luas Persegi adalah: {luas}')
        
elif menu == 'Luas segitiga':
    st.write('Menghitung Luas Segitiga')
    st.image('https://thumb.viva.co.id/media/frontend/thumbs3/2022/04/11/6253d9e7da7f4-rumus-luas-segitiga_1265_711.jpg', caption='rumus luas segitiga', width=400)
    def luas_segitiga(alas, tinggi):
        return 0.5 * alas * tinggi
    alas = st.number_input('Masukkan panjang alas segitiga', min_value=0, )
    tinggi = st.number_input('Masukkan tinggi segitiga', min_value=0, )
    if st.button('Hitung Luas Segitiga'):
        luas = luas_segitiga(alas, tinggi)
        st.success(f'Luas Segitiga adalah: {luas}')

elif menu == 'Luas Lingkaran':
    st.write('Menghitung Luas Lingkaran')
    


import pytest
import sqlite3
import os
from registration.registration import create_db, add_user, authenticate_user, display_users

@pytest.fixture(scope="module")
def setup_database():
    """Fixture untuk menyiapkan database sebelum pengujian dan membersihkannya setelah selesai."""
    create_db()
    yield
    try:
        os.remove('users.db')
    except PermissionError:
        pass

@pytest.fixture
def connection():
    """Fixture untuk mendapatkan koneksi database dan menutupnya setelah pengujian."""
    conn = sqlite3.connect('users.db')
    yield conn
    conn.close()


def test_create_db(setup_database, connection):
    """Menguji pembuatan database dan tabel pengguna."""
    cursor = connection.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users';")
    table_exists = cursor.fetchone()
    assert table_exists, "Tabel 'users' harus ada dalam database."

def test_add_new_user(setup_database, connection):
    """Menguji penambahan pengguna baru."""
    add_user('testuser', 'testuser@example.com', 'password123')
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE username='testuser';")
    user = cursor.fetchone()
    assert user, "Pengguna harus ditambahkan ke database."

# Berikut adalah pengujian yang bisa ditulis:
"""
Menguji percobaan menambahkan pengguna dengan nama pengguna yang sudah ada.
Menguji keberhasilan autentikasi pengguna.
Menguji autentikasi pengguna yang tidak ada.
Menguji autentikasi dengan kata sandi yang salah.
Menguji tampilan yang benar dari daftar pengguna.
"""

def test_add_existing_user():
    add_user('test', 'test@gmail.com', 'pass1')
    result = add_user('test', 'test@gmail.com', 'pass1')
    assert result is False, "test berhasil"

def test_authenticate_user():
    add_user('testuser1','tst@gmail.com' ,'pass2')
    test = authenticate_user('testuser1', 'pass2')
    print(test)
    assert  test is True, 'test berhasil'

def test_authenticate1_user():
    test = authenticate_user('testuser2', 'pass2')
    assert  test is False, 'test berhasil'

def test_password_benar_tidak():
    add_user('test123', 'tstqwe@gmail.com', 'benar')
    assert authenticate_user('test123', 'salah') is False, 'test berhasil'

def test_display_users(setup_database, connection):

    result = display_users()
    assert result == [('testuser', 'testuser@example.com'), ('test', 'test@gmail.com'), ('testuser1', 'tst@gmail.com'), ('test123', 'tstqwe@gmail.com')]

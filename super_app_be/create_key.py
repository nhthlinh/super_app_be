from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

# Tạo private key
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

# Xuất private key PEM
private_pem = private_key.private_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PrivateFormat.PKCS8,
    encryption_algorithm=serialization.NoEncryption()
)

# Tạo public key từ private key
public_key = private_key.public_key()

# Xuất public key PEM
public_pem = public_key.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
)

print("PRIVATE_KEY = '''\n", private_pem.decode(), "'''")
print("PUBLIC_KEY = '''\n", public_pem.decode(), "'''")


# PRIVATE_KEY = '''
#  -----BEGIN PRIVATE KEY-----
# MIIEvgIBADANBgkqhkiG9w0BAQEFAASCBKgwggSkAgEAAoIBAQC3/MDhhikgk0WXo2kAmna0pQ3nyHVNCcFjDodRH9a143tUcV/FAKQRQQbWheqok1TCk8/xQpzmwJB6FuRe9xsQ4sDJ0iSg+EiWsgrOg2PLbsRAZeyWheQjJZ3rqOxJc/Cu1Gvvn8YJs5DI8vOTz8YCo705W12t/jOlZh/R1rAMy2H3bNty3VFp92yDRrLbaa988Ung7WhNZVp900RGfwd24hpAsYK3bMQ18UgCsJ3NCz3SNVT5zWYczs8v/hbpO8NBIbXKfUS2jvJtMMh9VfZ2861pcn6qN+SNavIAOn9E4UQf/xFtvBkHdsdUOmIlNuteA98q4HLF8ai+ngCzewXtAgMBAAECggEAHZuopIJVCv94MwtigezZjn+DSdoJ+nBH9TtozkbL5DBr7+5gxZCxVm96/LnHRgKToM5tp7sbCc1SUrttW9TzP5fmA3R0XY0nDU0wjQQ64ol8PorIdH6udHOAwuRHxhhI0rGvfvvcwEHr2lKynQZSLKmR8XGBFVdzkznog/nDEgPACc4B8F8u4CUMDc3Ula4HClDZaz9LTcabEK4HiJ+GMykvVKdiVIN8W4hwRmyPcjhXl+Af/5Uklenri7Wh+1bPelbs07/Z1sRA4ZhsVB9ZnL750cBMLToieb2a2v2AR97jrTcDN/urmvFk+4szOlcjffEI+AN0irgs/g2LNMm7AQKBgQD+65fRiuPtF3aGRqqBFS+QmOkDHcY2x50cA2sGiB0M5iru9KOTJVWER7VPFysWU32BlaixjwFaqCJer9VK2yEr/IoHnVfozkbbnMtiHoKcqO93V9fPVjQQN+TMcONtFnxBRu5uTx6QzF8m/svzm8zJU10zVH5S/bU+uh/pqMsGgQKBgQC4xD+naEr4DgF1emBysYTgqExMDTTMJ6oA0Q+maDkCbOcfHaBROarGWCsnzrmipGOpa1fiD9pl/o8OsyEZBuM3J08WKNt7CQMZsbHmRz1VzBvdNdRcQG5Mzmdj0au68g8LqBnQbRT95+IFKspltl9Mh8SXJ7/wkOlYYJjn6CLBbQKBgQCHTcLSLJcXw6lcUeu0AeuyIwciaU5IyyB/uuy2lc5dh1loZZ7gviMqx+jbJt/uxLfL7QSR4eaFGNLNUSSzy6VKtIsKyZ/caIhBjnKBDNKkliIsRQq9+PI/XXtqa8y6nQGsoBpzoDkIAAHNL9ZO4fYLMd05HnLCV/k4ZxADNF02gQKBgQCz2Yugd9tpw7BV2y5g1j1itU+3Q6+d/gn0S4vxTkgX/UuoNR1lkz2RXid70zVNhLjiI/Piv822NGiqRWE1TEgF2sSX7GNgSvBypU5mufeROWHyHMC+n5T+PHfVaTXBfnd4wEOIZ3XkhT+0CegDw9bV1t5cyDuEfno1JaoRKxwRrQKBgApnoO9dTsRg1Aum+JTEZznWWLk5DJdNBqFyexCfOvgQ1KPjkeNFW4Jd1wMlEQYczdUSSLEl8G5lj++lzv3G5oCCRZxLVU1qqWJhVYX/Sb0gvsregEGo0dsI5JZ1ZrD68s2DbAAjNq35PQ1F0AALlTRJz65PLy6p+nHW0B8yJPFd
# -----END PRIVATE KEY-----
#  '''
# PUBLIC_KEY = '''
#  -----BEGIN PUBLIC KEY-----
# MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAt/zA4YYpIJNFl6NpAJp2
# tKUN58h1TQnBYw6HUR/WteN7VHFfxQCkEUEG1oXqqJNUwpPP8UKc5sCQehbkXvcb
# EOLAydIkoPhIlrIKzoNjy27EQGXsloXkIyWd66jsSXPwrtRr75/GCbOQyPLzk8/G
# AqO9OVtdrf4zpWYf0dawDMth92zbct1Rafdsg0ay22mvfPFJ4O1oTWVafdNERn8H
# duIaQLGCt2zENfFIArCdzQs90jVU+c1mHM7PL/4W6TvDQSG1yn1Eto7ybTDIfVX2
# dvOtaXJ+qjfkjWryADp/ROFEH/8RbbwZB3bHVDpiJTbrXgPfKuByxfGovp4As3sF
# 7QIDAQAB
# -----END PUBLIC KEY-----
#  '''







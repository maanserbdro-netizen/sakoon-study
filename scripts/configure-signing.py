from pathlib import Path

p = Path('android/app/build.gradle')
s = p.read_text()

if 'signingConfigs' not in s:
    marker = 'android {'
    block = """android {
    signingConfigs {
        release {
            storeFile file('../sakoon-release.p12')
            storeType 'PKCS12'
            storePassword 'sakoon1234'
            keyAlias 'sakoon'
            keyPassword 'sakoon1234'
        }
    }
"""
    s = s.replace(marker, block, 1)

if 'signingConfig signingConfigs.release' not in s:
    s = s.replace('buildTypes {\n        release {', 'buildTypes {\n        release {\n            signingConfig signingConfigs.release', 1)

p.write_text(s)
print('signing configured')

#!/usr/bin/env python3
"""Makes placeholder signing profiles for the TA PLUS bundle id from the upstream project's placeholder ones.

They only let the build finish: the IPA has to be signed again (Sideloadly, AltStore, ...) before it is installed.
Usage: make_profiles.py <build-system/fake-codesigning> <output directory> <bundle id> <team id>
"""
import datetime
import glob
import os
import plistlib
import shutil
import subprocess
import sys
import tempfile

OLD_BUNDLE_ID = 'ph.telegra.Telegraph'
OLD_TEAM_ID = 'C67CF9S4VU'


def openssl(arguments, data=None):
    result = subprocess.run(['openssl'] + arguments, input=data, capture_output=True)
    if result.returncode != 0:
        raise RuntimeError('openssl {} failed: {}'.format(arguments[0], result.stderr.decode(errors='replace')))
    return result.stdout


def key_and_certificate(p12_path):
    arguments = ['pkcs12', '-in', p12_path, '-passin', 'pass:', '-nodes']
    try:
        # OpenSSL 3 needs -legacy for this file; LibreSSL (macOS) does not know the option.
        return openssl(arguments + ['-legacy'])
    except RuntimeError:
        return openssl(arguments)


def main():
    source, destination, bundle_id, team_id = sys.argv[1:5]
    os.makedirs(destination + '/profiles', exist_ok=True)
    shutil.copytree(source + '/certs', destination + '/certs', dirs_exist_ok=True)
    with tempfile.TemporaryDirectory() as directory:
        pem_path = directory + '/signer.pem'
        with open(os.open(pem_path, os.O_WRONLY | os.O_CREAT, 0o600), 'wb') as file:
            file.write(key_and_certificate(source + '/certs/SelfSigned.p12'))
        count = 0
        for path in sorted(glob.glob(source + '/profiles/*.mobileprovision')):
            plist = openssl(['smime', '-inform', 'der', '-verify', '-noverify', '-in', path])
            plist = plist.replace(OLD_BUNDLE_ID.encode(), bundle_id.encode()).replace(OLD_TEAM_ID.encode(), team_id.encode())
            profile = plistlib.loads(plist)
            profile.pop('DER-Encoded-Profile', None)
            # Upstream's placeholders have run out, and the build refuses those.
            now = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None, microsecond=0)
            profile['CreationDate'] = now - datetime.timedelta(days=1)
            profile['ExpirationDate'] = now + datetime.timedelta(days=364)
            profile['TimeToLive'] = 365
            signed = openssl(['smime', '-sign', '-binary', '-nodetach', '-outform', 'der', '-signer', pem_path, '-inkey', pem_path], data=plistlib.dumps(profile))
            with open(destination + '/profiles/' + os.path.basename(path), 'wb') as file:
                file.write(signed)
            count += 1
    if count == 0:
        raise RuntimeError('no profiles found in ' + source)
    print('Made {} placeholder profiles for {}'.format(count, bundle_id))


if __name__ == '__main__':
    main()

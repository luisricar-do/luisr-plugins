"""Abre o Chrome headless com WebGL por software (swiftshader). Usado pelos outros scripts."""
import shutil
ARGS=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
async def launch(p):
    exe=shutil.which('google-chrome') or shutil.which('chromium')
    return await p.chromium.launch(executable_path=exe,args=ARGS) if exe else await p.chromium.launch(args=ARGS)

# SPDX-License-Identifier: GPL-3.0-or-later
"""Exercise connection metadata in both production information callbacks."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tests"))
from fixture_support import function

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--payload", type=Path, default=ROOT / "payload")
payload = parser.parse_args().payload
source = (payload / "wireless_ds4.c").read_text(encoding="utf-8-sig")
types = source[source.index("#define POORDS4_GAME_BRIDGE_MAGIC"):
               source.index("static pid_t g_game_bridge_direct_pid")]
start = source.rfind("static __attribute__", 0, source.index("\ngame_bridge_find_slot("))
end = source.index('__attribute__((noinline, used, section(".text.ds4gamebridge")))', start)
program = r'''
#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <string.h>
#include "wireless_ds4.h"
#include "pad_types.h"
''' + types + source[start:end] + r'''
static int native_result;
static unsigned native_type, native_geometry, native_calls;
static int32_t native_info(int32_t handle, void *out) {
    (void)handle; native_calls++;
    if (out) {
        uint8_t *p = out;
        memset(p, 0x5a, 48);
        p[4] = native_geometry ? 0x80 : 0; p[5] = native_geometry ? 7 : 0;
        p[6] = native_geometry ? 0x38 : 0; p[7] = native_geometry ? 4 : 0;
        p[10] = native_type;
    }
    return native_result;
}
''' + "\n".join("int32_t\n" + function(source, name) for name in (
    "game_pad_get_controller_info_stub", "game_pad_get_ext_controller_info_stub")) + r'''
#define CHECK(x) do { checks++; if (!(x)) { fprintf(stderr, "line=%d: %s\n", __LINE__, #x); return 1; } } while (0)
int main(void) {
    unsigned checks = 0;
    for (unsigned api = 0; api < 2; api++)
    for (unsigned type = 0; type < 3; type++)
    for (unsigned invalid = 0; invalid < 2; invalid++)
    for (unsigned error = 0; error < 2; error++)
    for (unsigned native = 0; native < 2; native++) {
        GamePadBridgeArgs a = {0};
        a.magic = POORDS4_GAME_BRIDGE_MAGIC;
        a.reserved1 = POORDS4_GAME_BRIDGE_LAYOUT_V1;
        a.pad_handle = 0x33000300; a.pad_size = sizeof(ScePadData);
        a.slots[0].pad_handle = a.pad_handle;
        a.slots[0].active = 1; a.slots[0].is_dualsense = native;
        a.slots[0].direct_packets = 1; a.slots[0].direct_seq = 2;
        a.slots[0].direct_lease = 100;
        ScePadData packet = {.connected = 1, .count = 7};
        memcpy(a.slots[0].direct_pad_data[0], &packet, sizeof packet);
        a.fp_get_controller_info_trampoline = (intptr_t)native_info;
        a.fp_get_ext_controller_info_trampoline = (intptr_t)native_info;
        native_type = type; native_geometry = !invalid; native_result = error ? -9 : 0;
        uint8_t out[64], expected[64]; memset(out, 0xa5, sizeof out);
        memcpy(expected, out, sizeof out); native_info(a.pad_handle, expected + 8);
        unsigned before = native_calls;
        int result = api ? game_pad_get_ext_controller_info_stub(a.pad_handle, out + 8, &a)
                         : game_pad_get_controller_info_stub(a.pad_handle, out + 8, &a);
        CHECK(native_calls == before + 1);
        CHECK(!memcmp(out, expected, 8) && !memcmp(out + 56, expected + 56, 8));
        if (native) {
            CHECK(result == native_result && !memcmp(out, expected, sizeof out));
        } else {
            CHECK(result == 0);
            CHECK(out[18] == ((invalid || error) ? 0 : type));
            CHECK(out[19] == 7 && out[20] == 1);
            CHECK(out[24] == 0 && out[25] == 0 && out[26] == 0 && out[27] == 0);
        }
    }
    printf("connection metadata checks=%u APIs=2 native-passthrough=1\n", checks);
    return 0;
}
'''
with tempfile.TemporaryDirectory(prefix="poords4-connection-type-") as temporary:
    directory = Path(temporary)
    c, executable = directory / "test.c", directory / "test"
    c.write_text(program)
    build = subprocess.run([os.environ.get("POORDS4_HOST_CC", "gcc"), "-std=c11", "-O2",
                            "-Wall", "-Wextra", "-I", str(payload), str(c), "-o", str(executable)],
                           capture_output=True, text=True)
    run = subprocess.run([str(executable)], capture_output=True, text=True) if not build.returncode else None
    result = {"compiled": not build.returncode, "passed": bool(run and not run.returncode),
              "output": run.stdout.strip() if run else "",
              "error": run.stderr if run else build.stderr[-4000:], "console_contacted": False}
    print(json.dumps(result, indent=2))
    sys.exit(0 if result["passed"] else 1)

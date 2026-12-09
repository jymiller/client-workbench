// SPDX-License-Identifier: Apache-2.0
if (Array.isArray(window.meetingVersion)) {
  const rendered = JSON.stringify(window.meetingVersion);
  async function check() {
    try {
      const response = await fetch("/api/version", {cache: "no-store"});
      if (response.ok && JSON.stringify(await response.json()) !== rendered) {
        location.reload();
        return;
      }
    } catch { /* Retry when the local service returns. */ }
    setTimeout(check, 1500);
  }
  check();
}

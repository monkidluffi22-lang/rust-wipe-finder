import type { CapacitorConfig } from "@capacitor/cli";

const config: CapacitorConfig = {
  appId: "com.rustwipefinder.app",
  appName: "Rust Wipe Finder",
  webDir: "www",
  server: {
    url: "https://monkidluffi22-lang.github.io/rust-wipe-finder/",
    cleartext: false
  }
};

export default config;

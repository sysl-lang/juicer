class Juicer < Formula
  desc "Static site generator with Markdown content, templates and themes"
  homepage "https://juicer.build/"
  version "REPLACE_VERSION"
  license "ISC"

  # The libraries the program is linked with. The programs it runs, `git` for `theme add` and `sass` and
  # `esbuild` for a site with [assets], are the reader's own, and a site that has no use for them builds
  # without them.
  depends_on "libavif"
  depends_on "libuv"
  depends_on "libyaml"
  depends_on "little-cms2"
  depends_on "oniguruma"
  depends_on "webp"

  on_macos do
    url "REPLACE_URL/juicer-#{version}-macos-arm64.tar.gz"
    sha256 "REPLACE_MACOS_ARM64"

    depends_on arch: :arm64
  end

  on_linux do
    url "REPLACE_URL/juicer-#{version}-linux-arm64.tar.gz"
    sha256 "REPLACE_LINUX_ARM64"

    depends_on "patchelf" => :build
    depends_on arch: :arm64
  end

  def install
    # The package is laid out as a prefix: bin, share/juicer/themes and share/doc/juicer.
    prefix.install Dir["*"]

    # The program names its libraries without saying where they are, for systems that have them in the
    # usual places. Homebrew's are in its own.
    return unless OS.linux?

    system "patchelf", "--set-interpreter", HOMEBREW_PREFIX/"lib/ld.so",
           "--set-rpath", HOMEBREW_PREFIX/"lib", bin/"juicer"
  end

  def caveats
    <<~EOS
      The official themes are in
        #{opt_pkgshare}/themes
      To use one, copy it and juicercommon into your site's themes directory.

      Sites with [assets] also need `brew install dart-sass esbuild`.
    EOS
  end

  test do
    assert_match "v#{version}", shell_output("#{bin}/juicer --version")

    (testpath/"site.toml").write <<~TOML
      title = "Probe"
      theme = "juicerdocs"

      [images]
      enabled = true
      widths = [40]
      formats = ["webp", "avif"]
    TOML
    (testpath/"content/_index.md").write <<~MARKDOWN
      ---
      title: Home
      ---

      Hello from **juicer**. [Next](next.md)
    MARKDOWN
    (testpath/"content/next.md").write <<~MARKDOWN
      ---
      title: Next
      layout: picture
      ---

      ```js
      const answer = 42
      ```
    MARKDOWN
    (testpath/"layouts/_default/picture.html").write <<~HTML
      {{ define main }}
      <img srcset="{{ srcset '/juicer-logo.png' 'webp' }}, {{ srcset '/juicer-logo.png' 'avif' }}">
      {{ .content }}
      {{ end }}
    HTML
    (testpath/"themes").mkpath
    cp_r [pkgshare/"themes/juicercommon", pkgshare/"themes/juicerdocs"], testpath/"themes"

    system bin/"juicer", "build", "-s", testpath, "-d", testpath/"out"
    assert_match "Hello from <strong>juicer</strong>", (testpath/"out/index.html").read
    assert_match "<span", (testpath/"out/next/index.html").read
    refute_empty Dir[testpath/"out/juicer-images/*.webp"]
    refute_empty Dir[testpath/"out/juicer-images/*.avif"]
  end
end

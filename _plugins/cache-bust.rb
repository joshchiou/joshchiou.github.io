# Appends ?<md5> to asset URLs so browsers fetch a file again only when it changes.
# based on https://distresssignal.org/busting-css-cache-with-jekyll-md5-hash
module Jekyll
  module CacheBust
    require 'digest/md5'

    # Hash of one file under assets/.
    def bust_file_cache(file_name)
      local = file_name.slice(file_name.index('assets/')..-1)
      "#{file_name}?#{Digest::MD5.hexdigest(File.read(File.join(site_source, local)))}"
    end

    # main.css is compiled from assets/css/main.scss, every partial in _sass/, and the icon glyphs in
    # _data/icons.yml, so hash all of them.
    def bust_css_cache(file_name)
      files = Dir[File.join(site_source, '_sass', '**', '*')].reject { |f| File.directory?(f) }.sort
      files += [File.join(site_source, 'assets', 'css', 'main.scss'), File.join(site_source, '_data', 'icons.yml')]
      "#{file_name}?#{Digest::MD5.hexdigest(files.map { |f| File.read(f) }.join)}"
    end

    private

    def site_source
      @context.registers[:site].source
    end
  end
end

Liquid::Template.register_filter(Jekyll::CacheBust)

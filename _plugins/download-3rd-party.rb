# Fill in {{version}} in the third_party_libraries URLs of _config.yml.
Jekyll::Hooks.register :site, :after_init do |site|
  site.config['third_party_libraries'].each do |key, value|
    next if key == 'download'

    version = value['version']
    value['url'].each do |type, url|
      if url.is_a?(Hash)
        url.each { |type2, url2| value['url'][type][type2] = url2.gsub('{{version}}', version) }
      else
        value['url'][type] = url.gsub('{{version}}', version)
      end
    end
  end
end

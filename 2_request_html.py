from requests_html import HTMLSession
session = HTMLSession()

r = session.get('https://python.org/')

print(r.text)

print(r.text)

print(r.html.links)
 
about = r.html.find('#about', first=True)

print(about.text)

about = r.html.find('#about', first=True)

print(about.attrs)

print(about.lineno)
 
print(about.find('a'))

print(r.html.search('Python is a {} language')[0])


print(r.html.links)

print(r.html.absolute_links)



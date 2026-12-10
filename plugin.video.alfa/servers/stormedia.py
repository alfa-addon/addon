# -*- coding: utf-8 -*-
from core import urlparse as alfa_urlparse
import re
from core import httptools
from core import scrapertools
from platformcode import logger
from bs4 import BeautifulSoup


def test_video_exists(page_url):
    logger.info("(page_url='%s')" % page_url)
    global data, server
    data = httptools.downloadpage(page_url).data
    server = scrapertools.get_domain_from_url(page_url).split(".")[-2]
    if "<h2>WE ARE SORRY</h2>" in data or '<title>404 Not Found</title>' in data:
        return False, "[%s] El fichero no existe o ha sido borrado" %server
    return True, ""


def get_video_url(page_url, video_password):
    logger.info("(page_url='%s')" % page_url)
    video_urls = []
    data = httptools.downloadpage(page_url).data
    soup = BeautifulSoup(data, "html5lib", from_encoding="utf-8")
    matches = soup.find('div', id='tip')
    if not matches:
        logger.error("stormedia: no se encontró el div 'tip' en %s" % page_url)
        return []
    id = matches["data-id"]
    servidor = matches["data-n"]
    data = matches['data-q']
    for elem in data.split(","):
        elem = elem.split(";")
        quality = elem[0]
        pal = elem[-1]
        num = elem[-2]
        vid = int(int(id)/1000)*1000
        url = alfa_urlparse.build_url(alfa_urlparse.urlunsplit(('https', u'{}.vstor.top'.format(servidor), "", "", "")), u'/whpvid/{}/{}/{}/{}/{}_{}.mp4'.format(num, pal, vid, id, id, quality))
        url = url.replace("_720p", "")
        video_urls.append(["[%s] %s" %(server,quality), url])
    video_urls.sort(key=lambda item: int( re.sub("\D", "", item[0])))
    return video_urls

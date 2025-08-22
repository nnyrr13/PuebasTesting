

from selenium import webdriver

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.udemy.com/join/passwordless-auth/?locale=es_ES&next=https%3A%2F%2Fwww.udemy.com%2Ftopic%2Feducation%2F%3Futm_source%3Dadwords%26utm_medium%3Dudemyads%26utm_campaign%3DBranded-Topic_la.ES_cc.LATAM%26campaigntype%3DSearch%26portfolio%3DBrandTopic%26language%3DES%26product%3DCourse%26test%3D%26audience%3DKeyword%26topic%3D%26priority%3D%26utm_content%3Ddeal4584%26utm_term%3D_._ag_122876122483_._ad_604109725179_._kw_educaci%25C3%25B3n%2520udemy_._de_c_._dm__._pl__._ti_kwd-1301459261225_._li_9077195_._pd__._%26matchtype%3Db%26gad_source%3D1%26gad_campaignid%3D12560398702%26gbraid%3D0AAAAADROdO0aJ2xy7UALDqm9tRQ12rt5-%26gclid%3DEAIaIQobChMI-O6LwojAjQMVnIFaBR1C5hCjEAAYASAAEgIujfD_BwE&response_type=html&action=login&mode")

driver.close()

"""Sample scraper application."""

from selenium import webdriver

driver = webdriver.Chrome()


def main():
    """Main entrypoint."""

    driver.get("https://www.fragrantica.com/designers/Hugo-Boss.html")

    element = driver.find_element("id", "brands")

    links = [
        x.get_property("href")
        for x in element.find_elements("xpath", "//div//h3//a[@href]")
    ]

    for link in links:
        get_fragrance_report(link)


def get_fragrance_report(link: str):
    """Generate fragrance report."""

    driver.get(link)

    title = driver.find_element("xpath", "//h1")

    print("\n\n=================")
    print(title.text)
    print("=================")

    elements = driver.find_elements("xpath", '//div[@class="cell accord-box"]/div')

    total = float(elements[0].value_of_css_property("width")[:-2])

    for element in elements:
        print(element.text, end=" ")
        v = float(element.value_of_css_property("width")[:-2])
        print(f"{round((v / total) * 100)}%")

    top_notes = driver.find_elements(
        "xpath", '//h4[b/text()="Top Notes"]/following-sibling::div[1]/div/div'
    )

    middle_notes = driver.find_elements(
        "xpath", '//h4[b/text()="Middle Notes"]/following-sibling::div[1]/div/div'
    )

    base_notes = driver.find_elements(
        "xpath", '//h4[b/text()="Base Notes"]/following-sibling::div[1]/div/div'
    )

    print("--------------Top Notes-----------------")
    for note in top_notes:
        print(note.text)

    print("--------------Middle Notes----------------")
    for note in middle_notes:
        print(note.text)

    print("--------------Base Notes----------------")
    for note in base_notes:
        print(note.text)


if __name__ == "__main__":
    main()
    driver.quit()


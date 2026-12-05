Feature: API /files

    Scenario: I get a 200 status code when we call /files
        When I make a GET request to the endpoint /files
        Then the status code should be 200
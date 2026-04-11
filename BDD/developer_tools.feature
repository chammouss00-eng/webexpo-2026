Feature: Mock Data Generation
  As a developer or tester
  I want to populate the database with realistic mock data
  So that I can test the platform at scale

  Scenario: Seeding a full environment
    Given a fresh database installation
    When I run the command "python manage.py seed_data --count 50"
    Then 50 citizen accounts should be created
    And each citizen should have linked KYC, tax, and transport records
    And a primary test account "test@dzid.dz" should be initialized with standard credentials

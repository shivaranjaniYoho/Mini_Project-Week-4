## Architecture

The application has a simple architecture. The user interacts with the React interface. FastAPI receives the request and communicates with the required components.

- React UI handles user interaction and file uploads.
- FastAPI manages user requests.
- Vector Store retrieves information from documents.
- CRM Tool retrieves customer information.
- PostgreSQL stores order information.

### Architecture Diagram

The following diagram shows how all the components are connected.

![Multi-Capability Assistant Architecture](architecture.png)

For a detailed diagram, see [architecture.md](architecture.md).
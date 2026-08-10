@Library('jenkins-shared-library') _

buildService(

    pythonProjects: [
        [path: 'pyproject.toml', name: 'owner-service']
    ],

    dockerProjects: [
        [path: 'services/owner_service/Dockerfile', name: 'owner-service', isPod: true],
        [path: 'nodes/owner_node/Dockerfile', name: 'owner-node', isPod: true],
        [path: 'database/Dockerfile', name: 'owner-database', isPod: true],
    ]
)
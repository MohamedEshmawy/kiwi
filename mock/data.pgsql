-- Users
INSERT INTO users (id, email, name, role, password) VALUES 
('u-1001', 'agent@example.com', 'Agent Smith', 'agent', 'password'),
('u-1002', 'client@example.com', 'Alice Johnson', 'client', 'password'),
('u-1003', 'bob@example.com', 'Bob Smith', 'client', 'password')
ON CONFLICT (id) DO NOTHING;

-- Tickets
INSERT INTO tickets (id, subject, description, status, priority, requester_id, created_at, updated_at) VALUES
('T-1024', 'Login page not loading', 'Infinite spinner on login.', 'Open', 'High', 'u-1002', NOW() - INTERVAL '2 hours', NOW()),
('T-1023', 'Password reset email failed', 'I requested a reset but got no email.', 'InProgress', 'Medium', 'u-1003', NOW() - INTERVAL '4 hours', NOW()),
('T-1022', 'Update profile picture', 'Cannot upload PNG files.', 'Resolved', 'Low', 'u-1002', NOW() - INTERVAL '1 day', NOW())
ON CONFLICT (id) DO NOTHING;

-- Messages
INSERT INTO ticket_messages (id, ticket_id, author_id, content, is_internal, created_at) VALUES
('m-1', 'T-1024', 'u-1002', 'I noticed this happens specifically on Chrome version 120.', false, NOW() - INTERVAL '1 hour'),
('m-2', 'T-1024', 'u-1001', 'Ticket priority upgraded to High based on keywords.', true, NOW() - INTERVAL '30 minutes')
ON CONFLICT (id) DO NOTHING;

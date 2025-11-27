import '@testing-library/jest-dom';
import React from 'react';
import { render, screen } from '@testing-library/react';
import Page from '../../components/Page';

test('renders Page component', () => {
  render(<Page />);
  expect(screen.getByText('Hello Testing')).toBeInTheDocument();
});

/**
 * Publications page controller
 * Handles filtering, sorting and charts
 */
(function() {
    'use strict';

    var allPublications = [];
    var filteredPublications = [];
    var currentSort = { column: 'year', ascending: false };

    document.addEventListener('DOMContentLoaded', async function() {
        showLoading(true);

        var data = await OpenAlexAPI.loadPublicationsFromFile();

        if (data) {
            allPublications = data.publications || [];
            filteredPublications = [].concat(allPublications);

            updateStatistics(data.statistics);
            OpenAlexAPI.populateYearFilter(allPublications);
            renderTable(filteredPublications);
            OpenAlexAPI.initPublicationsChart(data.statistics);
            OpenAlexAPI.initCitationsChart(allPublications);
        }

        showLoading(false);

        document.getElementById('search-input').addEventListener('input', applyFilters);
        document.getElementById('year-filter').addEventListener('change', applyFilters);
        document.getElementById('author-filter').addEventListener('change', applyFilters);

        // Sortable column headers via data-sort attribute
        document.querySelectorAll('th[data-sort]').forEach(function(th) {
            function handleSort() {
                sortTable(th.getAttribute('data-sort'));
            }
            th.addEventListener('click', handleSort);
            th.addEventListener('keydown', function(e) {
                if (e.key === 'Enter' || e.key === ' ') {
                    e.preventDefault();
                    handleSort();
                }
            });
        });
    });

    function showLoading(show) {
        document.getElementById('loading').style.display = show ? 'block' : 'none';
    }

    function updateStatistics(stats) {
        if (!stats) return;
        document.getElementById('stat-total').textContent =
            SiteUtils.formatNumber(stats.total_all_publications || 0);
        document.getElementById('stat-relevant').textContent =
            SiteUtils.formatNumber(stats.total_publications || 0);
        document.getElementById('stat-citations').textContent =
            SiteUtils.formatNumber(stats.total_citations || 0);
        document.getElementById('stat-recent').textContent =
            SiteUtils.formatNumber(stats.recent_count || 0);
    }

    function applyFilters() {
        var search = document.getElementById('search-input').value;
        var year = document.getElementById('year-filter').value;
        var author = document.getElementById('author-filter').value;

        filteredPublications = OpenAlexAPI.filterPublications(allPublications, { search: search, year: year, author: author });
        filteredPublications = OpenAlexAPI.sortPublications(
            filteredPublications,
            currentSort.column,
            currentSort.ascending
        );
        renderTable(filteredPublications);
    }

    function sortTable(column) {
        if (currentSort.column === column) {
            currentSort.ascending = !currentSort.ascending;
        } else {
            currentSort.column = column;
            currentSort.ascending = column === 'title';
        }

        // Update aria-sort on all sortable headers
        document.querySelectorAll('th[data-sort]').forEach(function(th) {
            if (th.getAttribute('data-sort') === column) {
                th.setAttribute('aria-sort', currentSort.ascending ? 'ascending' : 'descending');
            } else {
                th.setAttribute('aria-sort', 'none');
            }
        });

        filteredPublications = OpenAlexAPI.sortPublications(
            filteredPublications,
            currentSort.column,
            currentSort.ascending
        );
        renderTable(filteredPublications);
    }

    function renderTable(publications) {
        OpenAlexAPI.renderPublicationsTable(publications);
        var info = document.getElementById('pagination-info');
        info.textContent = 'Showing ' + publications.length + ' of ' + allPublications.length + ' publications';
    }
})();
